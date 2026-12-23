# HealthBridge

Understand your blood and urine report easily. A simple web app for learning.

**Live app:** https://healthbridge-9rhzxvqd9vnyeatyiymicr.streamlit.app

## What it does

- Enter your age and sex, then the values from your report
- Each value is compared with its reference range and marked Low, Normal, or High
- Groups tests into panels: CBC, sugar, lipid profile, kidney, liver, thyroid, vitamins and minerals, and urine
- Shows general food ideas for a few abnormal results
- Shows a doctor warning when any value is outside its range

## Important

- This tool does not diagnose disease or suggest treatment.
- The reference ranges are example values. Always use the ranges printed on your own lab report.
- Always consult a doctor before making any health decisions.

## Tech used

- Python
- Streamlit (web interface)
- GitHub and Streamlit Community Cloud (deployment)

## Run it locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Author

Pooja Murugan, Bioinformatics and Python Developer
