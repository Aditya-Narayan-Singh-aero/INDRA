"""
=============================================================================
I.N.D.R.A. - INTEGRATED NETWORK FOR DENIED-ENVIRONMENT RELAY AVIONICS
SUBSYSTEM 4: DATA SCIENCE & SIGNAL PROCESSING (ABHINAV)
MODULE: Digital Signal Processing (DSP) & Dynamic Software Schmitt Trigger
=============================================================================
Key Concepts Explained:
1. Nyquist-Shannon Theorem:
   Incoming stream is sampled at 1000 Hz, exceeding the Nyquist minimum
   for our optical data transmission.

2. FFT Frequency Domain Filtering:
   - 0 - 15 Hz: Constant daylight & DC battery offset (WIPED).
   - 45 - 55 Hz: Overhead AC fluorescent light interference (NOTCHED OUT).
   - 120 Hz: Li-Fi optical carrier and sidebands (PRESERVED).

3. Analytic Signal Envelope Extraction:
   Using Hilbert Transform to extract the demodulated baseband pulse envelope.

4. Dynamic Software Schmitt Trigger:
   Adaptive thresholding based on moving window statistics with hysteresis margin
   to guarantee chatter-free 0/1 digitization even as the optical link distance changes.
=============================================================================
"""

import numpy as np
from scipy.signal import hilbert
from typing import List


class OpticalSignalFilter:
    def __init__(self, sample_rate: float = 1000.0, carrier_freq: float = 120.0):
        self.sample_rate = sample_rate
        self.carrier_freq = carrier_freq

    def apply_fft_filter(self, raw_signal: np.ndarray) -> np.ndarray:
        """
        Converts raw signal into frequency domain, wipes DC/ambient daylight (0-15 Hz)
        and overhead AC room lighting (45-55 Hz), then transforms back to time domain.
        """
        n = len(raw_signal)
        if n == 0:
            return np.array([], dtype=float)

        fft_vals = np.fft.rfft(raw_signal)
        freqs = np.fft.rfftfreq(n, d=1.0 / self.sample_rate)

        # Tactical filter mask: Notch out 0-15 Hz (DC) and 45-55 Hz (50Hz hum)
        mask = np.ones_like(freqs, dtype=bool)
        mask[freqs <= 15.0] = False
        mask[(freqs >= 45.0) & (freqs <= 55.0)] = False
        # Also cut high-frequency noise above 300 Hz
        mask[freqs >= 300.0] = False

        filtered_fft = np.zeros_like(fft_vals)
        filtered_fft[mask] = fft_vals[mask]

        clean_signal = np.fft.irfft(filtered_fft, n=n)
        return clean_signal

    def extract_envelope(self, clean_carrier: np.ndarray) -> np.ndarray:
        """
        Demodulates 120 Hz optical pulses using Hilbert Transform analytic signal.
        """
        if len(clean_carrier) == 0:
            return np.array([], dtype=float)
        analytic = hilbert(clean_carrier)
        envelope = np.abs(analytic)
        return envelope


class DynamicSchmittTrigger:
    def __init__(self, hysteresis_fraction: float = 0.15):
        self.hysteresis_fraction = hysteresis_fraction
        self.current_state = 0

    def digitize_stream(self, envelope: np.ndarray) -> np.ndarray:
        """
        Converts analog envelope into crisp 0/1 bits using dynamic percentile
        thresholds and a hysteresis band.
        """
        n = len(envelope)
        if n == 0:
            return np.array([], dtype=int)

        p10 = float(np.percentile(envelope, 15))
        p90 = float(np.percentile(envelope, 85))
        midpoint = (p10 + p90) / 2.0
        margin = max((p90 - p10) * self.hysteresis_fraction, 1.0)

        high_thresh = midpoint + margin
        low_thresh = midpoint - margin

        binary_output = np.zeros(n, dtype=int)
        for i, val in enumerate(envelope):
            if val > high_thresh:
                self.current_state = 1
            elif val < low_thresh:
                self.current_state = 0
            binary_output[i] = self.current_state

        return binary_output
