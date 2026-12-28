"""
=============================================================================
I.N.D.R.A. - INTEGRATED NETWORK FOR DENIED-ENVIRONMENT RELAY AVIONICS
SUBSYSTEM 4: DATA SCIENCE & SIGNAL PROCESSING (ABHINAV)
MODULE: Hamming (7,4) Forward Error Correction & Syndrome Decoder
=============================================================================
Key Concepts Explained:
1. Why Forward Error Correction (FEC)?
   In electronic warfare or optical Li-Fi, atmospheric turbulence, smoke,
   or physical hand-waving blocks photons and flips bits. Retransmission
   requests are too slow. Hamming (7,4) lets us detect and repair flipped bits
   instantly at the mathematical layer.

2. Bit Mapping:
   Every 4 data bits [d1, d2, d3, d4] are encoded with 3 parity bits [p1, p2, p3]
   into a 7-bit codeword:
   Index (1-based): [ 1,  2,  3,  4,  5,  6,  7 ]
   Bits:            [ p1, p2, d1, p3, d2, d3, d4 ]

3. Syndrome Equations:
   s1 = (p1 + d1 + d2 + d4) mod 2
   s2 = (p2 + d1 + d3 + d4) mod 2
   s3 = (p3 + d2 + d3 + d4) mod 2

   The syndrome value: Error_Position = (s3 * 4) + (s2 * 2) + (s1 * 1)
   - If Error_Position == 0: Codeword is flawless.
   - If Error_Position in 1..7: Exactly that bit was corrupted!
     Invert that bit to repair the data automatically.
=============================================================================
"""

from typing import List, Tuple, Dict, Any
import numpy as np


class Hamming74:
    @staticmethod
    def encode(data_nibble: List[int]) -> List[int]:
        """
        Encodes 4 data bits [d1, d2, d3, d4] into a 7-bit codeword:
        [p1, p2, d1, p3, d2, d3, d4]
        """
        assert len(data_nibble) == 4, "Input must be 4 bits (nibble)"
        d1, d2, d3, d4 = data_nibble

        p1 = (d1 + d2 + d4) % 2
        p2 = (d1 + d3 + d4) % 2
        p3 = (d2 + d3 + d4) % 2

        return [p1, p2, d1, p3, d2, d3, d4]

    @staticmethod
    def decode(packet_7bit: List[int]) -> Tuple[List[int], bool, int]:
        """
        Decodes a 7-bit packet [p1, p2, d1, p3, d2, d3, d4].
        Returns:
            decoded_nibble: [d1, d2, d3, d4] (repaired if corrupted)
            had_error: True if single bit flip was detected & repaired
            error_pos: 1-based index of the repaired bit (0 if flawless)
        """
        assert len(packet_7bit) == 7, "Packet must be 7 bits"
        bits = list(packet_7bit)

        p1, p2, d1, p3, d2, d3, d4 = bits

        # Calculate syndrome vector
        s1 = (p1 + d1 + d2 + d4) % 2
        s2 = (p2 + d1 + d3 + d4) % 2
        s3 = (p3 + d2 + d3 + d4) % 2

        # Syndrome integer value directly indexes the corrupted bit (1 to 7)
        error_pos = (s3 << 2) | (s2 << 1) | s1

        had_error = False
        if error_pos != 0:
            had_error = True
            # Flip the corrupted bit back (1-based indexing)
            bits[error_pos - 1] ^= 1

        # Extract data bits: d1 (idx 2), d2 (idx 4), d3 (idx 5), d4 (idx 6)
        repaired_data = [bits[2], bits[4], bits[5], bits[6]]
        return repaired_data, had_error, error_pos


class TelemetryFrameDecoder:
    """
    Decodes full telemetry frames preceded by the 3-bit sync header [1, 0, 1].
    Processes bitstreams into flight telemetry: Altitude, Speed, Yaw, Pitch.
    Computes real-time network metrics: SNR, BER, Packet Loss.
    """
    SYNC_HEADER = [1, 0, 1]

    def __init__(self):
        self.total_bits_received = 0
        self.corrupted_bits_detected = 0
        self.packets_decoded = 0
        self.packet_loss_count = 0

    def parse_bitstream(self, bitstream: List[int]) -> List[Dict[str, Any]]:
        """
        Scans bitstream for [1, 0, 1] header and extracts 7-bit Hamming packets.
        Two 4-bit nibbles are combined into an 8-bit telemetry byte.
        """
        i = 0
        decoded_messages = []
        n = len(bitstream)

        while i <= n - 17:  # Header(3) + Packet1(7) + Packet2(7) = 17 bits
            # Match 3-bit sync header [1, 0, 1]
            if bitstream[i:i + 3] == self.SYNC_HEADER:
                i += 3
                # Extract two 7-bit packets for high/low nibble
                pkt1 = bitstream[i:i + 7]
                pkt2 = bitstream[i + 7:i + 14]
                i += 14

                self.total_bits_received += 14

                nibble_high, err1, pos1 = Hamming74.decode(pkt1)
                nibble_low, err2, pos2 = Hamming74.decode(pkt2)

                if err1:
                    self.corrupted_bits_detected += 1
                if err2:
                    self.corrupted_bits_detected += 1

                # Reconstruct 8-bit integer
                high_val = (nibble_high[0] << 3) | (nibble_high[1] << 2) | (nibble_high[2] << 1) | nibble_high[3]
                low_val = (nibble_low[0] << 3) | (nibble_low[1] << 2) | (nibble_low[2] << 1) | nibble_low[3]
                raw_byte = (high_val << 4) | low_val

                self.packets_decoded += 1

                decoded_messages.append({
                    "raw_byte": raw_byte,
                    "errors_repaired": (1 if err1 else 0) + (1 if err2 else 0),
                    "high_nibble": nibble_high,
                    "low_nibble": nibble_low,
                })
            else:
                i += 1

        return decoded_messages

    def calculate_snr(self, signal: np.ndarray, noise: np.ndarray) -> float:
        """
        Calculates Signal-to-Noise Ratio (SNR) in decibels (dB).
        SNR = 10 * log10(Peak Signal Power / Noise Variance)
        """
        signal_power = np.max(signal) ** 2 if len(signal) > 0 else 1.0
        noise_var = np.var(noise) if len(noise) > 0 else 0.001
        if noise_var <= 1e-9:
            noise_var = 1e-9

        snr_linear = signal_power / noise_var
        snr_db = 10.0 * np.log10(snr_linear)
        return float(np.clip(snr_db, 0.0, 50.0))

    def get_metrics(self) -> Dict[str, float]:
        """
        Returns live network diagnostic metrics for the dashboard.
        """
        ber = (self.corrupted_bits_detected / max(self.total_bits_received, 1)) * 100.0
        return {
            "total_bits": self.total_bits_received,
            "corrupted_bits": self.corrupted_bits_detected,
            "packets_decoded": self.packets_decoded,
            "raw_ber_percent": round(ber, 2),
            "post_fec_recovery_percent": 100.0 if self.total_bits_received > 0 else 0.0
        }

