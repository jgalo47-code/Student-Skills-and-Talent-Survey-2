# Data and Privacy Notes

- Respondents confirmed they are 18 or older and agreed to take part in the survey. Use the results only for the survey's purpose: planning trainings and talent programs.
- The survey collects no names or emails, but each row has a timestamp, program, and year level. In a small program or year, those could point to a specific person.
- `data/survey.xlsx` is the raw export, including timestamps. If the repository is public, anyone can download it. The app's "View cleaned data" section also shows the individual answers (without timestamps) to everyone who opens the app.

## Recommendations

1. **Private data:** keep the GitHub repository private if you do not want the raw survey public. Note that a free Streamlit Community Cloud account can deploy from private repositories only within its plan limits; check Streamlit's current terms.
2. **Public sharing:** if you must go public, remove the "View cleaned data" section from `streamlit_app.py` and share only aggregated charts. Consider replacing `data/survey.xlsx` with a version without timestamps.
3. **Small groups:** avoid reporting filtered results for fewer than five students.
4. **Retention:** decide how long the raw file is kept and who may access it.

Check your school's data privacy policy and any applicable law (for example the Data Privacy Act of 2012 in the Philippines) before publishing. This is general guidance, not legal advice.
