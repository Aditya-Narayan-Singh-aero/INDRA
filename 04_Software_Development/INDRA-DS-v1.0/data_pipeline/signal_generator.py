"""
=============================================================================
I.N.D.R.A. - INTEGRATED NETWORK FOR DENIED-ENVIRONMENT RELAY AVIONICS
SUBSYSTEM 4: DATA SCIENCE & UI (ABHINAV)
MODULE: High-Fidelity Synthetic Signal & Optical Noise Generator
=============================================================================
"""

import numpy as np
from typing import Tuple, List
from data_pipeline.hamming_decoder import Hamming74


class SyntheticOpticalChannel:
    def __init__(self, sample_rate: float = 1000.0, carrier_freq: float = 120.0, samples_per_bit: int = 50):
        self.sample_rate = sample_rate
        self.carrier_freq = carrier_freq
        self.samples_per_bit = samples_per_bit  # 50 samples @ 1000 Hz = 20 bits/sec

    def generate_frame(
        self,
        altitude: int = 1450,
        yaw: int = 45,
        noise_level: float = 0.25,
        simulate_hand_block: bool = False,
        flip_random_bit: bool = True
    ) -> Tuple[np.ndarray, np.ndarray, List[int], str, int]:
        """
        Simulates end-to-end transmission:
        - Altitude (0-255) encoded into two 4-bit nibbles -> two 7-bit Hamming codewords.
        - Preceded by 3-bit header [1, 0, 1].
        - Modulated onto 120 Hz carrier with 50 Hz room hum & DC sunlight drift.
        """
        val = altitude % 256
        high_nibble = [(val >> 7) & 1, (val >> 6) & 1, (val >> 5) & 1, (val >> 4) & 1]
        low_nibble = [(val >> 3) & 1, (val >> 2) & 1, (val >> 1) & 1, (val >> 0) & 1]

        pkt1 = Hamming74.encode(high_nibble)
        pkt2 = Hamming74.encode(low_nibble)

        flipped_bit_info = -1
        if flip_random_bit:
            # Deliberately flip 1 bit in packet 1 to prove auto-correction
            corrupted_idx = np.random.randint(0, 7)
            pkt1[corrupted_idx] ^= 1
            flipped_bit_info = corrupted_idx + 1  # 1-based index

        bitstream = [1, 0, 1] + pkt1 + pkt2
        total_samples = len(bitstream) * self.samples_per_bit
        t = np.linspace(0, total_samples / self.sample_rate, total_samples, endpoint=False)

        # Baseband pulse
        baseband = np.repeat(bitstream, self.samples_per_bit)

        # 120 Hz optical carrier modulation
        carrier = np.sin(2 * np.pi * self.carrier_freq * t)
        optical_signal = baseband * carrier * 350.0

        # Interference: Ambient daylight (DC) + 50 Hz AC lights + Gaussian thermal noise
        dc_ambient = 320.0 + 30.0 * np.sin(2 * np.pi * 0.1 * t)
        ac_hum = 90.0 * np.sin(2 * np.pi * 50.0 * t)
        noise = np.random.normal(0, noise_level * 60.0, total_samples)

        raw_analog = optical_signal + dc_ambient + ac_hum + noise

        if simulate_hand_block:
            block_start = int(0.35 * total_samples)
            block_end = int(0.65 * total_samples)
            raw_analog[block_start:block_end] *= 0.10

        raw_analog = np.clip(raw_analog, 0, 1023)
        telemetry_desc = f"[TX] ALT:{altitude}m | YAW:{yaw}° | ACK:TRUE"

        return raw_analog, baseband, bitstream, telemetry_desc, flipped_bit_info
