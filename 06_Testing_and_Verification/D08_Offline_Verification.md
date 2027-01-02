# Day 8 evidence verification

This optional tool checks the seven archived CSVs for internal consistency. It reads local files only. It never opens the camera or a serial port. It cannot establish whether the bench equipment worked or whether the data came from a particular device.

## Run offline

Use Node.js 18 or later. No package installation is required. From the repository root run:

```sh
cd 06_Testing_and_Verification
node check_day8.cjs
node test_day8.cjs
```

The first command after changing directories checks the published records. The second runs 30 test cases including deliberately altered copies held in memory. The originals stay unchanged. Node.js is optional and independent of the Python dashboard.

To examine a separate copy of all seven CSVs, run `node check_day8.cjs "path/to/copy"`. The regression tests always use the archived files next to the scripts.

## What the checker compares

| Evidence | Checks |
| --- | --- |
| [Live SRM](D08_SRM_Live.csv) and [HELLO playback](D08_HELLO_Replay.csv) | Source labels, ordering, ASCII, binary, CRC-8 and timing |
| [Terminal log](D08_Optical_Text_Log.csv) | Per-letter prefixes, LCD modes, final acceptance and the original HELLO timing |
| [Bench register](D08_Test_Log.csv) | Early faults, distance trials, blockage, retry and the blocked startup |
| [Tracking trace](D08_Tracking.csv) and [summary](D08_Tracking_Summary.csv) | Phase boundaries, coordinates, detection rates and missing frames |
| [Dashboard checks](D08_Dashboard_Checks.csv) | Recorded scenarios, accepted byte counts and stop conditions |

## Interpreting the result

Exit code 0 means the implemented checks passed. A nonzero exit indicates a mismatch or a file error. Check the named field against the original capture before correcting any export. Row numbers refer to data records, excluding the header.

The archived runs include genuine failures. A consistent evidence bundle must retain them. The blocked COM8 trial received no bytes, and the interrupted trial retained only S. Neither should be counted as a successful transmission.

This is a regression check for 2 January 2027. Its expected frame counts, timestamps and results belong to that session. Use separate files and new expectations for later trials. The CSV reader supports quoted fields and escaped quotes on one line per record.
