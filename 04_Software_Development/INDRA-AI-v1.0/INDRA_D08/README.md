# Day 8 optical bench tools

These are development versions. For the team demo, launch the DS dashboard and choose Recorded Trials.

| Script | Purpose |
| --- | --- |
| INDRA_D08_Dashboard.py | Text reception and HELLO replay |
| INDRA_Combined.py | First centre selection prototype |
| INDRA_Click.py | Frozen-frame selection |
| INDRA_Zoom.py | Magnified selection and adjustment |
| INDRA_Review.py | Offline trial review |

Use the existing virtual environment with Streamlit, NumPy and desktop OpenCV. Run `python -m streamlit run INDRA_Review.py --server.address 127.0.0.1` from this directory for offline review. Keep generated backup archives and logs private until reviewed.

The camera preview estimates the position of the taped receiver. A green dot can be offset from the sensing surface. These tools send no servo commands. Live transmission also requires the matching INDRA_Text.py and compatible firmware. Those dependencies have not been verified in this repository snapshot.
