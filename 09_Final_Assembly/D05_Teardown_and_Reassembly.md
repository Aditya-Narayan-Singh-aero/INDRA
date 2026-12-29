# I.N.D.R.A. • Teardown and reassembly checklist

Use this sheet after the last bench test. The taped PAN mount is temporary. Save the measurements and reuse the electronics. Dismantle every cardboard assembly before packing.

## Capture the working layout

- [ ] Photograph the top, underside, connector orientation and cable exits. Include a ruler and mark the front.
- [ ] Record the PAN axis location and cutout size from the real part. Keep the 15 × 15 cm base as a flat template only if useful.
- [ ] Record the marker-to-LDR offset, lighting, threshold, LED distance and board ports if measured.
- [ ] Save the tested code, sketches, configuration, evidence, slide deck and offline video twice. Open each backup.
- [ ] Note which features ran live and which require the dry run or recorded fallback.

## Disconnect and pack

- [ ] Stop the tracker and disconnect the receiver dashboard. Remove external power and USB. Remove cells and protect loose terminals.
- [ ] Label leads at both ends. Support the servo case while releasing the tape. Protect the horn and avoid pulling on wires.
- [ ] Remove the brace, base and any temporary TILT support. Pack the electronics separately from the cardboard.
- [ ] Bag A • transmitter Uno, large breadboard, LED, resistor, USB cable and jumpers.
- [ ] Bag B • receiver Uno, small breadboard, LDR, potentiometer, LCD, USB cable, marker and jumpers.
- [ ] Bag C • PAN and TILT servos, horns, screws in a small closed bag, verified supply parts if available.
- [ ] Tools • AP850, probes, yellow screwdriver, labels, tape and spares. Count components before sealing.

## Rebuild in order

1. Check for damage. Match the boards to saved sketches and actual serial ports.
2. Restore the stationary link. Confirm the LCD, live receiver page, known byte sequence, rejection and recovery.
3. Check camera alignment and marker offset with servo output disabled. Record any false locks.
4. Restore only previously verified motion. Repeat supply, polarity, common ground, clearance, center and stop checks before integration. Keep the laser disconnected.
5. Finish the case and labels. Repeat the demo, including one offline fallback. Record the final configuration.

| Restore record | Before packing | After assembly |
| --- | --- | --- |
| Board roles, ports and firmware | | |
| LED distance, threshold and lighting | | |
| Marker offset and camera mode | | |
| Servo status and travel limits | | |
| Accepted frames, errors and fallback | | |
