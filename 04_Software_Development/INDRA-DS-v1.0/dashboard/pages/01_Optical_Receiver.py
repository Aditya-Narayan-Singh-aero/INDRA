"""INDRA • Arduino B / indra_rx_crc8. Install in dashboard/pages.
Launch via dashboard/app.py or run this file directly with Streamlit.
Only opens COM8 on request. Never writes commands or substitutes simulation.
"""
import csv
import io
import re
import threading
import time
from collections import Counter, deque
from datetime import datetime, timedelta, timezone

import serial
import streamlit as st

PORT = "COM8"
BAUD = 115200
IST = timezone(timedelta(hours=5, minutes=30))
VALID = "CRC OK"
READY = "INDRA_RX_CRC8_READY"


def crc8(value):
    for _ in range(8):
        value = ((value << 1) ^ (7 if value & 128 else 0)) & 255
    return value


def parse(line):
    m = re.fullmatch(r"RX=([0-9]{1,3}) CRC=([0-9]{1,3}) OK", line)
    if m:
        data, check = map(int, m.groups())
        if max(data, check) <= 255:
            return (VALID if crc8(data) == check else "PC CRC mismatch", data, check)
    reject = re.fullmatch(r"REJECT CRC ERROR data=([0-9]{1,3})", line)
    if reject and int(reject[1]) <= 255:
        return "CRC rejection", int(reject[1]), None
    status = {READY: "Waiting for sync", "NO SIGNAL": "NO SIGNAL",
              "REJECT FRAME ERROR": "Frame rejection"}
    return status.get(line, "Unrecognized line"), None, None


class Receiver:
    def __init__(self):
        self.link = None
        self.lock = threading.Lock()
        self.buffer = b""
        self.rows = deque(maxlen=5000)
        self.counts = Counter()
        self.event = "Waiting for receiver"
        self.last = None
        self.error = ""
        self.touched = self.updated = time.monotonic()

    def connect(self):
        self.link = serial.Serial(PORT, BAUD, timeout=0)
        self.touched = self.updated = time.monotonic()
        threading.Thread(target=self.release_if_idle, daemon=True).start()

    def release_if_idle(self):
        # A closed browser or page switch must not leave the Uno locked.
        while True:
            time.sleep(5)
            with self.lock:
                if self.link is None:
                    return
                if time.monotonic() - self.touched > 30:
                    self.release()
                    return

    def release(self):
        link, self.link = self.link, None
        if link is not None:
            try:
                link.close()
            except OSError as exc:
                self.error = str(exc)

    def poll(self):
        with self.lock:
            self.touched = time.monotonic()
            if self.link is None:
                return
            try:
                size = min(self.link.in_waiting, 8192)
                if size:
                    self.feed(self.link.read(size))
            except OSError as exc:
                self.error = str(exc)
                self.release()

    def feed(self, chunk):
        self.buffer += chunk
        while b"\n" in self.buffer:
            raw, self.buffer = self.buffer.split(b"\n", 1)
            line = raw.rstrip(b"\r").decode("ascii", errors="replace")
            if not line:
                continue
            self.event, data, check = parse(line)
            self.counts[self.event] += 1
            if self.event == VALID:
                self.last = data, check
            elif line == READY:
                self.last = None
            self.updated = time.monotonic()
            stamp = datetime.now(IST).strftime("%Y-%m-%d %H:%M:%S")
            # Unknown input is never interpreted as a number or spreadsheet formula.
            self.rows.append((stamp, self.event, data, check,
                              line[:100] if self.event != "Unrecognized line" else "[invalid]"))
        if len(self.buffer) > 256:
            self.buffer = b"[oversize]"


def show(rx):
    rx.poll()
    connected = rx.link is not None
    if rx.error:
        st.error(f"COM8 unavailable. Close Serial Monitor and Serial Plotter, then reconnect. {rx.error}")
    if not connected:
        st.info("Disconnected · Showing saved session values." if rx.rows else
                "Disconnected · Click Connect COM8 to begin.")
    else:
        age = int(time.monotonic() - rx.updated)
        if rx.event == "NO SIGNAL":
            st.warning("NO SIGNAL · Receiver reported loss of optical transitions.")
        elif age >= 26:
            st.warning("No recent serial messages. Check the receiver and USB connection.")
        elif rx.event == VALID:
            st.success("CRC OK · Receiver and PC checks agree.")
        elif rx.event.startswith("Waiting"):
            st.info("Waiting for sync · Allow up to 25 seconds for the first complete frame.")
        else:
            st.error(rx.event + " · Last valid values retained.")
        st.caption(f"COM8 open  ·  {age} s since last event or connection  ·  11.5 s per transmission")
    a, b, c, d = st.columns(4)
    a.metric("Last valid byte", rx.last[0] if rx.last else "—")
    b.metric("Last valid CRC", rx.last[1] if rx.last else "—")
    c.metric("Accepted", rx.counts[VALID])
    d.metric("Rejected", sum(rx.counts[k] for k in
                              ("CRC rejection", "Frame rejection", "PC CRC mismatch")))
    st.caption(f"Signal loss events  {rx.counts['NO SIGNAL']}   ·   "
               f"Unrecognized lines  {rx.counts['Unrecognized line']}   ·   "
               "Counts cover received messages only.")
    if rx.rows:
        st.subheader("Receiver log")
        st.code("\n".join(f"{row[0][11:]}  {row[-1]}" for row in list(rx.rows)[-12:]),
                language="text")
        st.caption("Latest 12 messages · PC receipt times in IST")
        if not connected:
            out = io.StringIO()
            writer = csv.writer(out)
            writer.writerow(["Received IST", "Event", "Byte", "CRC", "Serial message"])
            writer.writerows(rx.rows)
            st.download_button("Download log CSV", out.getvalue(),
                               "INDRA_COM8_log.csv", "text/csv")
            st.caption("Export includes up to 5,000 latest events. Reconnecting starts a new log.")


def main():
    st.set_page_config(page_title="INDRA | Optical Receiver", layout="wide")
    st.caption("I.N.D.R.A.   /   RECEIVER B   /   USB SERIAL")
    st.title("Optical Receiver")
    st.write("COM8 · 115200 baud · Read only · No simulated data")
    st.caption("Close Arduino Serial Monitor before connecting. Opening the port can restart "
               "the Uno. Disconnect before changing pages or uploading firmware.")
    key = "indra_rx_session"
    if key not in st.session_state:
        st.session_state[key] = Receiver()
    rx = st.session_state[key]
    connect, disconnect = st.columns(2)
    if connect.button("Connect COM8", type="primary") and rx.link is None:
        rx = st.session_state[key] = Receiver()
        try:
            rx.connect()
        except OSError as exc:
            rx.error = str(exc)
    if disconnect.button("Disconnect"):
        with rx.lock:
            rx.release()
    if rx.link is not None and hasattr(st, "fragment"):
        st.fragment(run_every=1.0)(show)(rx)
    else:
        show(rx)
        if rx.link is not None:
            time.sleep(1)
            st.rerun()


if __name__ == "__main__":
    main()
