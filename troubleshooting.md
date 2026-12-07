# Troubleshooting

| Problem | Cause | Fix |
|---|---|---|
| "This file does not exist" (Main file path) | `streamlit_app.py` is not on the `main` branch, or it is inside a folder | Open the repository on GitHub and check that `streamlit_app.py` is at the top level. If it is in a folder, enter the full path, e.g. `Student-Skills-and-Talent-Survey/streamlit_app.py`. |
| App shows "No .xlsx dataset found" | The survey file is missing or in the wrong place | Upload it as `data/survey.xlsx` (or any `.xlsx` in the repository's top level). |
| `ModuleNotFoundError` on deploy or locally | `requirements.txt` is missing or incomplete | Upload `requirements.txt` as provided: streamlit, pandas, openpyxl, plotly. |
| `StopIteration` or a column error on startup | The new Google Forms export has different column headings | Keep the question headings (A1., A2., B1., C1., D1., D2., E1. [..], F1., G1.) and the ratings columns "[Technical", "[Communication", "[Leadership", "[Creative". |
| A new program spelling appears as a separate bar | Program is a free-text answer | Edit the program name in the Excel file so the spellings match. |
| Changes on GitHub do not appear | The app is cached or still rebuilding | Wait a minute and refresh, or choose **Reboot app** in the Streamlit app menu. |
| Files ended up one folder too deep | The outer folder was uploaded instead of its contents | Move the files to the top level, or set the Main file path to include the folder name. |
