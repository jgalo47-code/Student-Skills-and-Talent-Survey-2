# Deploy on Streamlit Community Cloud

## 1. Prepare the GitHub repository

The repository must have these files at the **top level** of the `main` branch:

- `streamlit_app.py`
- `requirements.txt`
- `data/survey.xlsx` (the `data` folder with the file inside)

Check that `streamlit_app.py` is listed on the repository's front page, not inside another folder.

## 2. Upload the files

**Web upload**
1. Open https://github.com/jgalo47-code/Student-Skills-and-Talent-Survey.
2. Click **Add file > Upload files**.
3. Unzip the project first, open the `Student-Skills-and-Talent-Survey` folder, select **everything inside it**, and drag it into GitHub. Do not drag the outer folder itself, or the files end up one level too deep.
4. Click **Commit changes**.

Hidden items (`.streamlit` and `.gitignore`) may not drag in on some systems. They are optional, and the app works without them.

**Command line**
```bash
cd Student-Skills-and-Talent-Survey
git init
git add .
git commit -m "Add Streamlit dashboard"
git branch -M main
git remote add origin https://github.com/jgalo47-code/Student-Skills-and-Talent-Survey.git
git push -u origin main
```

## 3. Deploy

1. Go to https://share.streamlit.io and sign in with GitHub.
2. Click **Create app** and choose to deploy from a GitHub repository.
3. Fill in:
   - Repository: `jgalo47-code/Student-Skills-and-Talent-Survey`
   - Branch: `main`
   - Main file path: `streamlit_app.py`
4. Click **Deploy**. The first build takes a few minutes while packages install.

## 4. Update later

Replace `data/survey.xlsx` on GitHub (open the file and use the upload or replace option) and commit. The app reloads with the new data.
