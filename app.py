import streamlit as st

st.set_page_config(page_title="HealthBridge", page_icon="🩺", layout="centered")

st.markdown("""
<style>
.card {padding:12px 16px;border-radius:12px;margin-bottom:8px;color:#1f2937;}
.normal {background:#e8f8f0;border-left:6px solid #22a06b;}
.low {background:#e8f1fb;border-left:6px solid #2f80ed;}
.high {background:#fdecea;border-left:6px solid #e5484d;}
.header {background:linear-gradient(90deg,#0b5cad,#1fa2a6);padding:18px;border-radius:14px;color:white;margin-bottom:18px;}
</style>
<div class="header">
  <h1 style="margin:0;">🩺 HealthBridge</h1>
  <p style="margin:4px 0 0 0;">Understand your report easily. For learning only.</p>
</div>
""", unsafe_allow_html=True)

# Typical adult example ranges (low, high). Replace with the ranges printed on YOUR report.
PANELS = {
    "Blood: CBC": {
        "Hemoglobin (g/dL)": (12.0, 16.0),
        "RBC count (million/µL)": (4.2, 5.9),
        "WBC count (cells/µL)": (4000, 11000),
        "Platelet count (/µL)": (150000, 450000),
        "PCV / Hematocrit (%)": (36, 46),
        "MCV (fL)": (80, 100),
        "MCH (pg)": (27, 33),
        "MCHC (g/dL)": (32, 36),
    },
    "Blood: Sugar": {
        "Fasting glucose (mg/dL)": (70, 99),
        "Post-meal glucose (mg/dL)": (70, 140),
        "HbA1c (%)": (4.0, 5.6),
    },
    "Blood: Lipid profile": {
        "Total cholesterol (mg/dL)": (0, 200),
        "LDL cholesterol (mg/dL)": (0, 100),
        "HDL cholesterol (mg/dL)": (40, 200),
        "Triglycerides (mg/dL)": (0, 150),
    },
    "Blood: Kidney": {
        "Creatinine (mg/dL)": (0.6, 1.3),
        "Urea (mg/dL)": (15, 45),
        "Uric acid (mg/dL)": (3.5, 7.2),
        "Sodium (mmol/L)": (135, 145),
        "Potassium (mmol/L)": (3.5, 5.1),
    },
    "Blood: Liver": {
        "ALT / SGPT (U/L)": (7, 56),
        "AST / SGOT (U/L)": (10, 40),
        "Bilirubin total (mg/dL)": (0.1, 1.2),
        "Alkaline phosphatase (U/L)": (44, 147),
        "Albumin (g/dL)": (3.5, 5.0),
    },
    "Blood: Thyroid": {
        "TSH (mIU/L)": (0.4, 4.0),
        "T4 (µg/dL)": (5.0, 12.0),
        "T3 (ng/dL)": (80, 200),
    },
    "Blood: Vitamins & minerals": {
        "Vitamin D (ng/mL)": (30, 100),
        "Vitamin B12 (pg/mL)": (200, 900),
        "Iron (µg/dL)": (60, 170),
        "Ferritin (ng/mL)": (30, 300),
    },
    "Urine": {
        "Urine pH": (4.5, 8.0),
        "Specific gravity": (1.005, 1.030),
        "Urine protein (mg/dL)": (0, 14),
        "Urine glucose (mg/dL)": (0, 15),
        "Pus cells (per HPF)": (0, 5),
        "RBC in urine (per HPF)": (0, 2),
    },
}

# General food ideas only. Not a treatment. Only some tests have tips.
FOOD_TIPS = {
    "Hemoglobin (g/dL)": {"Low": "Iron-rich foods such as spinach, beetroot, dates, ragi, and eggs. Vitamin C foods like guava help absorption."},
    "Iron (µg/dL)": {"Low": "Iron-rich foods such as greens, pulses, dates, and eggs, with vitamin C foods alongside."},
    "Fasting glucose (mg/dL)": {"High": "Whole grains, vegetables, and pulses instead of sugary drinks and sweets."},
    "Total cholesterol (mg/dL)": {"High": "Oats, nuts, beans, and fibre-rich fruits. Cut back on fried and processed foods."},
    "Vitamin D (ng/mL)": {"Low": "Morning sunlight, eggs, fish, and vitamin D fortified milk."},
}

def status_of(value, low, high):
    if value < low:
        return "Low", "low"
    if value > high:
        return "High", "high"
    return "Normal", "normal"

def show_results(filled):
    abnormal = 0
    for panel, tests in PANELS.items():
        for name, value in filled.get(panel, {}).items():
            low, high = tests[name]
            label, css = status_of(value, low, high)
            st.markdown(
                f'<div class="card {css}"><b>{name}</b>: {value}<br>'
                f'{label} (range {low} – {high})</div>',
                unsafe_allow_html=True,
            )
            if label != "Normal":
                abnormal += 1
                tip = FOOD_TIPS.get(name, {}).get(label)
                if tip:
                    st.info(f"General food ideas: {tip}")
    if abnormal:
        st.warning(f"{abnormal} value(s) are outside the normal range. "
                   "Please consult a doctor before making any changes based on this.")
    else:
        st.success("All entered values are within these ranges.")

st.write("Enter the values from your report. Leave any test blank to skip it.")

with st.form("report"):
    entered = {}
    for panel, tests in PANELS.items():
        with st.expander(panel):
            cols = st.columns(2)
            entered[panel] = {}
            for i, (name, (low, high)) in enumerate(tests.items()):
                with cols[i % 2]:
                    entered[panel][name] = st.number_input(
                        name, value=None, step=0.1, key=f"{panel}-{name}",
                        placeholder=f"{low} – {high}",
                    )
    submitted = st.form_submit_button("Check report", type="primary", use_container_width=True)

if submitted:
    filled = {
        panel: {k: v for k, v in vals.items() if v is not None}
        for panel, vals in entered.items()
    }
    if not any(filled.values()):
        st.info("Please enter at least one value.")
    else:
        show_results(filled)

st.divider()
st.caption(
    "⚠️ This is a learning tool. It does not diagnose disease, and food ideas are general only. "
    "Always consult a doctor. For severe pain, breathing difficulty, or fainting, get emergency care immediately."
)
