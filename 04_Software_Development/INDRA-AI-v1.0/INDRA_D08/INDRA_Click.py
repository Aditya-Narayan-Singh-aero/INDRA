"""Local Streamlit panel for Day 8. Keep beside the unchanged INDRA_Text.py.
python -m streamlit run INDRA_Click.py --server.address 127.0.0.1 --server.port 8504
"""
import csv
from datetime import datetime
from html import escape
from io import StringIO
from pathlib import Path
import re
import subprocess
import sys
import threading
import time

import streamlit as st

READER = Path(__file__).resolve().with_name("INDRA_Text.py")
# Day 8 HELLO serial log. Numbers and timestamps are from the physical test.
REPLAY = [(12.3,72,255),(23.8,69,220),(35.3,76,227),(46.8,76,227),(58.3,79,234)]
REPLAY_MODE = "Replay · HELLO"
LIVE_MODE = "Live · LED link"
RX_LINE = re.compile(r"([0-9]+[.]\d+)s +RX=(\d+) CRC=(\d+) OK  \|  (.*)")

def crc8(n):
    for _ in range(8):
        n = ((n << 1) ^ (7 if n & 128 else 0)) & 255
    return n

def validate(message, tx, rx):
    if not re.fullmatch(r"[ -~]{1,16}",message) or not message.strip():
        raise ValueError("Enter 1–16 printable ASCII characters, including at least one visible character.")
    if tx == rx or not all(re.fullmatch("COM[1-9][0-9]{0,3}",p) for p in (tx,rx)):
        raise ValueError("Choose two different COM ports, such as COM3 and COM8.")

def append_frame(job,seconds,value,check,partial):
    if not 32 <= value <= 126 or crc8(value) != check:
        raise ValueError("Invalid byte or CRC. Check LED alignment.")
    text = ''.join(chr(row[1]) for row in job['rows'])+chr(value)
    if partial != text or len(text)>len(job['message']):
        raise ValueError("Unexpected receiver sequence.")
    job['rows'].append((seconds,value,check))

def run_live(job):
    validate(job['message'], job['tx'], job['rx'])
    args = [sys.executable, "-u", str(READER), "--live",
            "--tx",job['tx'],"--rx",job['rx'],"--text="+job['message']]
    # No shell. The existing reader checks both firmware banners before writing to TX.
    passed = False
    stop_reason = ""
    with subprocess.Popen(args,cwd=str(READER.parent),stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT,text=True,errors="replace") as proc:
        timer=threading.Timer(30+12*len(job['message']),proc.kill)
        timer.daemon=True
        timer.start()
        try:
            for line in proc.stdout:
                line=line.rstrip("\r\n")
                job["log"].append(line)
                m=RX_LINE.fullmatch(line)
                if m:
                    append_frame(job,float(m[1]),int(m[2]),int(m[3]),m[4])
                elif line.startswith("LIVE |"):
                    job['stage']="Waiting for light pulses"
                elif line.startswith("STOP |"):
                    stop_reason=line
                elif line=="LIVE PASS | "+job["message"]:
                    passed=True
            code=proc.wait()
        finally:
            timer.cancel()
            if proc.poll() is None:
                proc.kill()
    if code or not passed:
        raise ValueError(stop_reason or "Reader stopped. See the diagnostic log and check the ports.")

def worker(job,guard):
    try:
        if job["live"]:
            run_live(job)
        else:
            for i,(s,b,c) in enumerate(REPLAY):
                time.sleep(1)
                append_frame(job,s,b,c,"HELLO"[:i+1])
        if ''.join(chr(row[1]) for row in job['rows']) != job['message']:
            raise ValueError("Received text differs from the sent message.")
        job["state"]="complete"
    except Exception as error:
        job["error"]=str(error)
        job["state"]="error"
    finally:
        if guard is not None:
            guard.release()

@st.cache_resource
def live_guard():
    return threading.Lock()

def download_csv(job):
    out=StringIO()
    writer=csv.writer(out)
    writer.writerow(["source","outcome","frame","elapsed_s","ascii","binary","crc8","byte_check"])
    for i,(seconds,b,c) in enumerate(job["rows"],1):
        writer.writerow(["live" if job["live"] else "replay",job["state"],i,seconds,b,f"{b:08b}",c,"OK"])
    return out.getvalue()

def render(job):
    if not job:
        st.info("Run the recorded HELLO test or select the live LED link.")
        return
    state=job["state"]
    rows=list(job["rows"])
    got="".join(chr(v) for _,v,_ in rows)
    n=len(job["message"])
    mode="LIVE  /  "+job["tx"]+" → "+job["rx"] if job["live"] else "REPLAY  /  RECORDED DATA"
    badges=mode+"  ·  "+str(len(rows))+" / "+str(n)+" BYTES"
    text=escape(got) if got else "…"
    st.markdown(f"""<div style="background:#0b202b;border:1px solid #296070;border-radius:16px;padding:20px 24px;color:#c7e9ed">
    <div style="font:600 13px monospace;letter-spacing:1px">{badges}</div>
    <div style="color:#65f4c6;font:bold clamp(22px,4vw,46px) monospace;white-space:pre;overflow-x:auto;margin:14px 0">{text}</div>
    <div style="font-size:14px">Received text &nbsp; / &nbsp; CRC-8 checked per byte</div></div>""",unsafe_allow_html=True)
    st.progress(min(len(rows)/n,1.0))
    if state=="complete":
        if job["live"]:
            st.success("LIVE PASS · Every received character matches the submitted message.")
        else:
            st.success("REPLAY COMPLETE · All five recorded bytes passed the CRC check. No ports opened.")
    elif state=="error":
        st.error("Transmission stopped. See details below. Wait for the LED to finish before retrying.")
        st.text(job["error"])
    else:
        if not job["live"]:
            st.caption("Accelerated replay · Table times are from the original test.")
        else:
            st.caption(f"{job['stage']}  ·  {int(time.monotonic()-job['start'])} s since launch  ·  Keep the boards stationary.")
    if rows:
        st.table([{"Frame":i,"Received at":f"{sec:.1f} s","Letter":chr(b) if b!=32 else "Space",
                   "ASCII":b,"Bits":f"{b:08b}","CRC-8":c,"Check":"OK"} for i,(sec,b,c) in enumerate(rows,1)])
    if state!="running":
        if rows:
            kind="live" if job['live'] else "replay"
            st.download_button("Save frame log",download_csv(job),f"INDRA_{kind}_{job['stamp']}.csv","text/csv")
        if job["log"]:
            with st.expander("Reader diagnostics",expanded=state=="error"):
                st.code("\n".join(job["log"]),language="text")

import cv2 as cv
sys.path.insert(0,str(READER.parent.parent))
from INDRA_LDR_DryRun_v2 import Tracker,W,H

def capture(s):
    cap=None
    try:
        cap=cv.VideoCapture(2,cv.CAP_DSHOW)
        if not cap.isOpened():
            raise RuntimeError("Camera 2 unavailable. Close other camera apps.")
        for k,v in [(5,30),(3,1280),(4,720),(6,cv.VideoWriter_fourcc(*"MJPG"))]:
            cap.set(k,v)
        tracker=None
        while not s['stop'] and time.monotonic()-s['heartbeat']<12:
            ok,raw=cap.read()
            if not ok:
                raise RuntimeError("Camera stopped returning frames.")
            frame=cv.resize(raw,(W,H),interpolation=cv.INTER_AREA)
            now=time.monotonic()
            center=(W//2,H//2)
            if s['lock']:
                s['lock']=False
                tracker=None
                frozen=frame.copy()
                title="INDRA - click LDR centre | Esc cancels"
                clicks=[]
                s['selecting']=True
                try:
                    cv.namedWindow(title,cv.WINDOW_AUTOSIZE)
                    cv.setMouseCallback(title,lambda event,x,y,flags,param: clicks.append((x,y)) if event==cv.EVENT_LBUTTONDOWN else None)
                    deadline=time.monotonic()+60
                    while not s['stop'] and time.monotonic()<deadline and time.monotonic()-s['heartbeat']<12:
                        cv.imshow(title,frozen)
                        key=cv.waitKey(25)&255
                        if key in (27,113) or cv.getWindowProperty(title,cv.WND_PROP_VISIBLE)<1:
                            break
                        if clicks:
                            try:
                                tracker=Tracker(frozen,*clicks[0])
                                start=time.monotonic()
                            except ValueError as err:
                                s['hint']=str(err)+' · Select again'
                            break
                finally:
                    s['selecting']=False
                    try:
                        cv.destroyWindow(title)
                        cv.waitKey(1)
                    except cv.error:
                        pass
                continue
            if tracker is None:
                label=s.get('hint','Select LDR, then click the sensor face in the separate window.')
            else:
                pt,score,reason=tracker.locate(frame,now-start)
                label='No visual match'
                if pt is not None:
                    cv.circle(frame,pt,12,(90,255,100),2)
                    cv.circle(frame,pt,2,(90,255,100),-1)
                    label=f'Visual match  ·  x {pt[0]}   y {pt[1]}'
            s['view']=(frame,label,now)
    except Exception as exc:
        s['error']=str(exc)
    finally:
        if cap is not None:
            cap.release()
        s['ended']=True

def camera():
    st.subheader('LDR tracking')
    st.caption('Lenovo FHD  /  DirectShow 2  ·  Preview only  ·  Servos disabled')
    s=st.session_state.get('vision')
    if not s:
        if st.button('Start camera'):
            s=dict(stop=False,lock=False,heartbeat=time.monotonic())
            st.session_state.vision=s
            threading.Thread(target=capture,args=(s,),daemon=True).start()
            st.rerun()
        return
    a,b=st.columns(2)
    if a.button('Select LDR'):
        s['lock']=True
    if b.button('Stop camera'):
        s['stop']=True
        del st.session_state['vision']
        st.rerun()
    @st.fragment(run_every=0.1)
    def preview():
        s['heartbeat']=time.monotonic()
        view=s.get('view')
        if s.get('ended'):
            st.warning(s.get('error','Preview timed out.')+' Stop and restart the camera.')
        elif s.get('selecting'):
            st.info('Switch to the frozen OpenCV window. Click the LDR centre or press Esc.')
        elif view is None:
            st.caption('Opening camera…')
        elif time.monotonic()-view[2]>1:
            st.warning('Waiting for fresh frames')
        else:
            st.image(view[0],channels='BGR',width='stretch')
            st.caption(view[1])
    preview()
    st.caption('The green dot estimates sensor position. Only the receiver checks the optical link.')


def main():
    st.set_page_config(page_title="INDRA | Optical text", layout="wide")
    st.markdown("""<style>.block-container{max-width:1640px;padding-top:3.5rem}
    div[data-testid="stProgress"] div[role="progressbar"]>div>div{background-color:#0ca987}</style>""",unsafe_allow_html=True)
    st.caption("I.N.D.R.A.    /    OPTICAL COMMUNICATION    /    DAY 08")
    st.title("Optical link & tracking")
    job=st.session_state.get("link_job")
    busy=bool(job and job["state"]=="running")
    left,vision,right=st.columns([3,5,5])
    with vision:
        camera()
    with left:
        st.subheader("Transmitter")
        mode=st.radio("Source",[REPLAY_MODE,LIVE_MODE],disabled=busy)
        live=mode==LIVE_MODE
        if job and job["live"]!=live and not busy:
            job=None
            st.session_state.pop("link_job",None)
        if live:
            st.caption("Close Serial Monitor and any other receiver dashboard. Starting resets both Unos. Leave the LED and LDR aligned.")
            message=st.text_input("Message",value="HI",max_chars=16,disabled=busy)
            c1,c2=st.columns(2)
            tx=c1.text_input("LED transmitter","COM3",disabled=busy).strip().upper()
            rx=c2.text_input("LDR receiver","COM8",disabled=busy).strip().upper()
            st.caption(f"About {1+11.5*len(message):.0f} seconds plus board startup. Printable ASCII only.")
        else:
            tx,rx,message="COM3","COM8","HELLO"
            st.caption("A five-second replay of the HELLO log. No serial connection.")
        go=st.button("Transmit" if live else "Replay HELLO",type="primary",disabled=busy)
        if go:
            guard=None
            try:
                validate(message,tx,rx)
                if live:
                    if not READER.is_file():
                        raise ValueError("Place this dashboard next to INDRA_Text.py.")
                    guard=live_guard()
                    if not guard.acquire(blocking=False):
                        raise ValueError("A live transmission is already running.")
            except ValueError as exc:
                st.error(str(exc))
            else:
                job=dict(rows=[],message=message,tx=tx,rx=rx,live=live,state="running",
                         start=time.monotonic(),stage="Checking both boards",log=[],
                         stamp=datetime.now().strftime("%Y%m%d_%H%M%S"))
                st.session_state["link_job"]=job
                threading.Thread(target=worker,args=(job,guard),daemon=True).start()
                st.rerun()
        st.caption("Only Transmit opens serial ports. Leave this tab open until the result appears.")
    with right:
        st.subheader("Receiver")
        @st.fragment(run_every=0.5 if busy else None)
        def panel():
            if busy and job["state"]!="running":
                st.rerun()
            render(job)
        panel()

if __name__=="__main__":
    main()
