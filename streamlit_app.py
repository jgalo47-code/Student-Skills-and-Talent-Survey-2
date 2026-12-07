"""Student Skills and Talent Survey dashboard (Streamlit).
Run locally:  streamlit run streamlit_app.py"""
import glob
import os
import re
from collections import Counter

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Student Skills and Talent Dashboard", page_icon="📊", layout="wide")

KEEP = ["Cultural, music, dance, or arts group", "Music, dance, and performing arts"]
TRAINING_ORDER = ["0", "1", "2", "3", "4", "5 or more"]


def multi(v):
    """Split a multi-select cell into options (commas inside brackets or known options are kept)."""
    if pd.isna(v):
        return []
    s = str(v)
    for i, k in enumerate(KEEP):
        s = s.replace(k, f"@@{i}@@")
    s = re.sub(r"\(([^)]*)\)", lambda m: "(" + m.group(1).replace(",", ";") + ")", s)
    out = []
    for p in re.split(r",\s*", s):
        p = p.strip()
        if p:
            out.append(re.sub(r"@@(\d)@@", lambda m: KEEP[int(m.group(1))], p).replace(";", ","))
    return out


def clean_program(v):
    v = re.sub(r"\s+", " ", str(v).strip()).title()
    v = re.sub(r"^Bs ", "BS ", v)
    return v.upper() if re.fullmatch(r"Bs\w+", v) else v


def rating(v):
    return int(str(v)[0]) if pd.notna(v) and str(v)[0].isdigit() else None


@st.cache_data
def load():
    here = os.path.dirname(os.path.abspath(__file__))
    files = sorted(glob.glob(os.path.join(here, "data", "*.xlsx")) + glob.glob(os.path.join(here, "*.xlsx")))
    if not files:
        return None
    df = pd.read_excel(files[0])
    col = lambda p: next(c for c in df.columns if p in c)
    out = pd.DataFrame({
        "program": df[col("A1.")].map(clean_program),
        "year": df[col("A2.")].astype(str).str.strip(),
        "skills": df[col("B1.")].map(multi),
        "interests": df[col("C1.")].map(multi),
        "trainings": df[col("D1.")].astype(str).str.strip(),
        "topics": df[col("D2.")].map(multi),
        "activities": df[col("F1.")].map(multi),
        "wanted": df[col("G1.")].map(multi),
    })
    for k in ["Technical", "Communication", "Leadership", "Creative"]:
        out[k] = df[col(f"[{k}")].map(rating)
    return out


def tally(series):
    return Counter(v for items in series for v in items).most_common()


def bar(title, items, n, slot):
    if not items:
        slot.info("No data for this selection.")
        return
    d = pd.DataFrame(items, columns=["Option", "Count"])
    d["Label"] = d["Count"].map(lambda c: f"{c} ({c / n:.0%})")
    fig = px.bar(d, x="Count", y="Option", orientation="h", text="Label")
    fig.update_layout(
        title=title, xaxis_title=None, yaxis_title=None, yaxis=dict(autorange="reversed"),
        height=max(260, 34 * len(d) + 90), margin=dict(l=10, r=10, t=50, b=10),
    )
    fig.update_traces(textposition="outside", cliponaxis=False)
    slot.plotly_chart(fig)


data = load()
st.title("📊 Student Skills and Talent Dashboard")
if data is None:
    st.error("No .xlsx dataset found. Put the survey export in the `data/` folder (for example `data/survey.xlsx`).")
    st.stop()

# Filters
st.sidebar.header("Filters")
programs = st.sidebar.multiselect("Program", sorted(data["program"].unique()))
years = st.sidebar.multiselect("Year level", sorted(data["year"].unique()))
df = data
if programs:
    df = df[df["program"].isin(programs)]
if years:
    df = df[df["year"].isin(years)]
n = len(df)
st.caption(f"Showing {n} of {len(data)} survey responses")
if n == 0:
    st.warning("No responses match these filters.")
    st.stop()

top = lambda col: (tally(df[col]) or [("n/a", 0)])[0][0]
k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Responses", n)
k2.metric("No trainings attended", f"{(df['trainings'] == '0').mean():.0%}")
k3.metric("Top skill", top("skills"))
k4.metric("Top interest", top("interests"))
k5.metric("Most wanted workshop", top("wanted"))

tab1, tab2, tab3, tab4 = st.tabs(["Respondents", "Skills and interests", "Training", "Workshops wanted"])

with tab1:
    a, b = st.columns(2)
    bar("Respondents by program", [(k, v) for k, v in df["program"].value_counts().items()], n, a)
    bar("Respondents by year level", [(k, v) for k, v in df["year"].value_counts().sort_index().items()], n, b)
    bar("Activities joined", tally(df["activities"]), n, st)

with tab2:
    a, b = st.columns(2)
    bar("Skills students have", tally(df["skills"]), n, a)
    bar("Areas of interest", tally(df["interests"]), n, b)
    avg = df[["Technical", "Communication", "Leadership", "Creative"]].mean().round(2)
    fig = px.bar(x=avg.index, y=avg.values, text=avg.values, range_y=[0, 5],
                 labels={"x": "", "y": "Average (1 to 5)"}, title="Average self-rating (1 = very low, 5 = very high)")
    fig.update_layout(height=340, margin=dict(l=10, r=10, t=50, b=10))
    st.plotly_chart(fig)

with tab3:
    a, b = st.columns(2)
    counts = df["trainings"].value_counts()
    order = [(k, int(counts[k])) for k in TRAINING_ORDER if k in counts] + \
            [(k, int(v)) for k, v in counts.items() if k not in TRAINING_ORDER]
    bar("Trainings attended since enrolling", order, n, a)
    bar("Training topics attended", tally(df["topics"]), n, b)

with tab4:
    bar("Workshops students want the university to offer", tally(df["wanted"]), n, st)

with st.expander("View cleaned data"):
    show = df.copy()
    for c in ["skills", "interests", "topics", "activities", "wanted"]:
        show[c] = show[c].map(", ".join)
    st.dataframe(show, hide_index=True)
