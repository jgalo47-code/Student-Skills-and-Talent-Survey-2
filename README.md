# Student Skills and Talent Survey Dashboard

An interactive Streamlit dashboard that turns the *Student Skills and Talent Survey* (40 responses) into a skills and talent repository: what skills students have, what they want to learn, which trainings they attended, and which workshops the university should offer.

## Repository contents

```
Student-Skills-and-Talent-Survey/
├── streamlit_app.py        <- MAIN FILE (the app)
├── requirements.txt        <- Python packages
├── data/
│   └── survey.xlsx         <- survey responses
├── .streamlit/
│   └── config.toml         <- app theme and settings
├── docs/
│   ├── user-guide.md
│   ├── data-dictionary.md
│   ├── deploy-streamlit.md
│   ├── data-privacy.md
│   └── troubleshooting.md
├── .gitignore
└── README.md
```

## Quick start

**Run on your computer**
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

**Deploy online (Streamlit Community Cloud)**

| Field | Value |
|---|---|
| Repository | `jgalo47-code/Student-Skills-and-Talent-Survey` |
| Branch | `main` |
| Main file path | `streamlit_app.py` |

Full steps are in [docs/deploy-streamlit.md](docs/deploy-streamlit.md).

## What the dashboard shows

- Summary cards: responses, share with no trainings, top skill, top interest, most wanted workshop
- Sidebar filters for program and year level
- Four tabs: Respondents, Skills and interests, Training, Workshops wanted
- A "View cleaned data" table

## Documentation

- [User guide](docs/user-guide.md): how to read and use the dashboard
- [Data dictionary](docs/data-dictionary.md): every survey column and how it is cleaned
- [Deploy on Streamlit](docs/deploy-streamlit.md): GitHub upload and deployment steps
- [Data and privacy notes](docs/data-privacy.md): read before making the repository public
- [Troubleshooting](docs/troubleshooting.md): fixes for common errors

## Updating the data

1. Replace `data/survey.xlsx` with the new Google Forms export (same columns).
2. Commit the change to `main`. A deployed Streamlit app picks it up automatically.
