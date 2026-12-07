# Data Dictionary

Source: `data/survey.xlsx` (Google Forms export, sheet `Form Responses 1`, 40 responses, 15 columns). Multi-select answers are stored as comma-separated text in a single cell.

| Column | Section | Type | Description |
|---|---|---|---|
| Timestamp | Meta | datetime | When the form was submitted. **Not used** by the dashboard. |
| Consent ("I am at least 18 years old...") | Meta | single choice | Agreement to take part. **Not used** by the dashboard. |
| A1. Academic program | A | text | Free-text program name (e.g. BS Information System). Cleaned for capitalization. |
| A2. Year level | A | single choice | 1st Year to 4th Year. |
| B1. Skills you have | B | multi-select | Skills the student already has (e.g. Graphic design, Public speaking). Includes "Other (please specify)". |
| C1. Areas of interest | C | multi-select | Areas the student wants to learn or do more of. |
| D1. Trainings attended | D | single choice | Number of trainings, seminars, or workshops since enrolling: 0, 1, 2, 3, 4, "5 or more". |
| D2. Training topics | D | multi-select | Topics of the trainings attended. |
| E1. [Area] | E | text | Stray form row; **ignored**. |
| E1. [Technical skills] | E | rating | Self-rating, "1 Very low" to "5 Very high" (stored as text such as "3 Average"). |
| E1. [Communication skills] | E | rating | Same scale. |
| E1. [Leadership skills] | E | rating | Same scale. |
| E1. [Creative skills] | E | rating | Same scale. |
| F1. Activities | F | multi-select | Activities the student takes part in. May be blank. |
| G1. Wanted workshops | G | multi-select | Trainings or workshops the student wants the university to offer. |

## How the dashboard processes the data

- **Rating text to number:** the leading digit is taken ("3 Average" becomes 3). Blank ratings are skipped in averages.
- **Multi-select splitting:** cells are split on commas, except for commas inside parentheses and inside these two options, which are kept whole: "Cultural, music, dance, or arts group" and "Music, dance, and performing arts".
- **Program names:** extra spaces removed, title case applied, `BS` kept uppercase. A name like "Bsce" becomes "BSCE". Genuinely different spellings (for example "BS Entrep") are not merged.
- **Percentages** for multi-select charts are the share of respondents who chose the option, so they can add up to more than 100%.

## Known data quality notes

- Program is free text, so new spellings can appear in future exports and may need a manual merge.
- Some respondents left F1 (activities) blank; they are counted in the total but add nothing to that chart.
- With 40 responses, filtering by program and year produces very small groups. Treat those results as indicative only.
