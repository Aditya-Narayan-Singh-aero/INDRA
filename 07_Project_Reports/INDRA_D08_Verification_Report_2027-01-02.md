# I.N.D.R.A. | Day 8 engineering report
2 January 2027 IST • Optical text, receiver tracking and dashboard integration

## Bench results
Two Arduino Unos exchanged printable ASCII through a red LED and a light-dependent resistor (LDR). The PC sent the message to the transmitter over USB. The receiver decoded light pulses, checked CRC-8 per byte and reported accepted bytes over its own USB connection.

INDRA and HELLO each completed in 58.3 seconds. SRM took 35.3 seconds. All 13 characters in these three successful runs matched. This count excludes interrupted trials and offline replays. The original INDRA run used numeric LCD output. The later SRM test showed the message on both the LCD and dashboard.

## Distance and interruption
Early attempts failed even at short range. After checking a possibly loose orange jumper, HI passed once at 1 cm and once at 2 cm. At 2.5 and 3 cm the receiver reported NO SIGNAL. Two centimetres was the longest successful gap tested with this setup. Repeatability remains unmeasured.

Blocking the light after S left one valid byte on the dashboard and triggered NO SIGNAL. A new SRM transmission succeeded after the obstruction was removed. This demonstrates manual recovery. The receiver did not reconstruct the missing characters.

## Camera and tracking
The external webcam reached 30.05 fps at 720p with a dark image. A brighter setup measured 19.89 fps. In the guided trial, the tracker matched 60/78 stationary frames, 159/159 moving frames, 0/51 hidden frames and 100/100 return frames. The log also includes transitions as the board left and re-entered view.

A visual match measures template similarity. It does not prove precise sensor alignment. Early previews showed an offset. The operator reported better placement after selecting the LDR on a 5× enlarged frame.

## Dashboard integration
The local copy of the DS dashboard retained Mission Control and Optical Receiver. Optical Link and Recorded Trials appeared in the same sidebar. Offline checks covered HELLO, complete SRM, interrupted SRM and the missing COM8 startup banner. Replay timestamps use the original measurements. The simulation panel does not represent measured flight or link data.

## Open issue and next checks
In the combined live trial, the software did not receive INDRA_RX_CRC8_READY on COM8. It stopped before opening the transmitter port. This event gives no evidence of a failed LED. The physical cause remains unresolved.

In Chennai, confirm the assigned ports and startup banners, check that the transmitter pin matches the installed sketch after the D7/D8 change, then repeat SRM while tracking. Capture the dot, LCD and CRC log together. Physical servo motion and automatic optical alignment remain unverified.

## Reproducing the data checks

Follow the [offline verification guide](../06_Testing_and_Verification/D08_Offline_Verification.md) to recompute CRC-8 values and compare the tracking summary with the 463 raw frames. The 13 accepted characters refer to the two CLI messages plus live SRM. The separate HELLO replay reuses five of those records.

## Schedule
3 January — Verify the offline backup, rehearse the demo and finish packing before the 8 PM train.
4 January — Travel. No required bench work.
5–7 January — Rebuild, check power and wiring, test each subsystem, then rehearse the integrated demonstration.
8 January — Hackathon.
