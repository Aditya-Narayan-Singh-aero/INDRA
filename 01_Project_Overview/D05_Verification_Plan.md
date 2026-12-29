# I.N.D.R.A. • Verification plan after Day 5

The stationary optical link is the baseline. The temporary PAN fit has only been checked without power. These are proposed tests.

## Bench checks

1. Repeat the empty scene and chair test with servo output disabled. Test a removable marker beside the LDR. Record its offset, false locks and three removal-and-return trials. Aim for zero false locks and three successful returns.
2. Send three cycles of 0, 255, 170, 85, 204 and 165. Require all 18 in order with valid CRC in stable light. Report missing, rejected and incorrect frames separately. Repeat after changing light.
3. In separate trials, block and restore the light path and inject a bad frame. Check that the receiver reports loss, rejects the bad frame and accepts the next valid frame.
4. Use the two boards for optical reception and transmission. Verify the controller assignment separately before considering simultaneous motion. Give the receiver dashboard exclusive use of its serial port.
5. Keep the laser disconnected. Require a verified external supply, secure connectors, polarity, common ground, stable mounting and clear travel before powered checks. After simulation, check each axis separately near center, then together. Stop on slipping, binding, jitter, sag or resets.

## Demonstration criteria

- Rehearse three cold starts, a 20-minute stability run, recovery and offline playback.
- Keep the stationary LED and LDR demonstration if motion is unverified. Label the camera dry run and simulated dashboard separately.
- Save the tested configuration, logs and evidence before dismantling. Repeat accepted tests after final assembly.
