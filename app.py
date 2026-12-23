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

# Ranges are example values. Keys:
# "child" (under 13), "teen" (13-17), "adult" (18-59), "senior" (60+)
# "_male" / "_female" suffix where sex matters, and "any" as the fallback.
# Always replace with the ranges printed on YOUR report.
PANELS = {
    "Blood: CBC": {
        "Hemoglobin (g/dL)": {
            "child": (11.5, 15.5), "teen": (12.0, 16.0),
            "adult_male": (13.0, 17.0), "adult_female": (12.0, 15.5),
            "senior_male": (13.0, 17.0), "senior_female": (12.0, 15.0),
        },
        "RBC count (million/µL)": {"any": (4.2, 5.9)},
        "WBC count (cells/µL)": {"child": (5000, 15000), "any": (4000, 11000)},
        "Platelet count (/µL)": {"any": (150000, 450000)},
        "PCV / Hematocrit (%)": {
            "adult_male": (40, 50), "adult_female": (36, 46), "any": (36, 46),
        },
        "MCV (fL)": {"child": (75, 95), "any": (80, 100)},
        "MCH (pg)": {"any": (27, 33)},
        "MCHC (g/dL)": {"any": (32, 36)},
    },
    "Blood: Sugar": {
        "Fasting glucose (mg/dL)": {"child": (70, 100), "any": (70, 99)},
        "Post-meal glucose (mg/dL)": {"any": (70, 140)},
        "HbA1c (%)": {"any": (4.0, 5.6)},
    },
    "Blood: Lipid profile": {
        "Total cholesterol (mg/dL)": {"child": (0, 170), "any": (0, 200)},
        "LDL cholesterol (mg/dL)": {"any": (0, 100)},
        "HDL cholesterol (mg/dL)": {
            "adult_male": (40, 200), "adult_female": (50, 200), "any": (40, 200),
        },
        "Triglycerides (mg/dL)": {"child": (0, 90), "any": (0, 150)},
    },
    "Blood: Kidney": {
        "Creatinine (mg/dL)": {
            "child": (0.3, 0.7), "teen": (0.5, 1.0),
            "adult_male": (0.7, 1.3), "adult_female": (0.6, 1.1),
            "any": (0.6, 1.3),
        },
        "Urea (mg/dL)": {"child": (5, 18), "any": (15, 45)},
        "Uric acid (mg/dL)": {
            "adult_male": (3.5, 7.2), "adult_female": (2.6, 6.0), "any": (3.5, 7.2),
        },
        "Sodium (mmol/L)": {"any": (135, 145)},
        "Potassium (mmol/L)": {"any": (3.5, 5.1)},
    },
    "Blood: Liver": {
        "ALT / SGPT (U/L)": {"any": (7, 56)},
        "AST / SGOT (U/L)": {"any": (10, 40)},
        "Bilirubin total (mg/dL)": {"any": (0.1, 1.2)},
        "Alkaline phosphatase (U/L)": {"child": (150, 400), "any": (44, 147)},
        "Albumin (g/dL)": {"any": (3.5, 5.0)},
    },
    "Blood: Thyroid": {
        "TSH (mIU/L)": {"any": (0.4, 4.0)},
        "T4 (µg/dL)": {"any": (5.0, 12.0)},
        "T3 (ng/dL)": {"any": (80, 200)},
    },
    "Blood: Vitamins & minerals": {
        "Vitamin D (ng/mL)": {"any": (30, 100)},
        "Vitamin B12 (pg/mL)": {"any": (200, 900)},
        "Iron (µg/dL)": {
            "adult_male": (65, 175), "adult_female": (50, 170), "any": (60, 170),
        },
        "Ferritin (ng/mL)": {
            "adult_male": (24, 336), "adult_female": (11, 307), "any": (30, 300),
        },
    },
    "Urine": {
        "Urine pH": {"any": (4.5, 8.0)},
        "Specific gravity": {"any": (1.005, 1.030)},
        "Urine protein (mg/dL)": {"any": (0, 14)},
        "Urine glucose (mg/dL)": {"any": (0, 15)},
        "Pus cells (per HPF)": {"any": (0, 5)},
        "RBC in urine (per HPF)": {"any": (0, 2)},
    },
}

FOOD_TIPS = {
    "Hemoglobin (g/dL)": {"Low": "Iron-rich foods such as spinach, beetroot, dates, ragi, and eggs. Vitamin C foods like guava help absorption."},
    "Iron (µg/dL)": {"Low": "Iron-rich foods such as greens, pulses, dates, and eggs, with vitamin C foods alongside."},
    "Fasting glucose (mg/dL)": {"High": "Whole grains, vegetables, and pulses instead of sugary drinks and sweets."},
    "Total cholesterol (mg/dL)": {"High": "Oats, nuts, beans, and fibre-rich fruits. Cut back on fried and processed foods."},
    "Vitamin D (ng/mL)": {"Low": "Morning sunlight, eggs, fish, and vitamin D fortified milk."},
}

def age_group(age):
    if age < 13:
        return "child"
    if age < 18:
        return "teen"
    if age < 60:
        return "adult"
    return "senior"

def get_range(ranges, age, sex):
    group = age_group(age)
    for key in (f"{group}_{sex}", group, "any"):
        if key in ranges:
            return ranges[key]
    return None

def status_of(value, low, high):
    if value < low:
        return "Low", "low"
    if value > high:
        return "High", "high"
    return "Normal", "normal"

def show_results(filled, age, sex):
    abnormal = 0
    group_label = f"{age_group(age).capitalize()}, {sex}"
    for panel, tests in PANELS.items():
        for name, value in filled.get(panel, {}).items():
            low, high = get_range(tests[name], age, sex)
            label, css = status_of(value, low, high)
            st.markdown(
                f'<div class="card {css}"><b>{name}</b>: {value}<br>'
                f'{label} (range {low} – {high}, {group_label})</div>',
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

st.write("Enter your age and sex first, then the values from your report.")

col_a, col_b = st.columns(2)
with col_a:
    age = st.number_input("Age (years)", min_value=0, max_value=120, value=30, step=1)
with col_b:
    sex = st.radio("Sex", ["male", "female"], horizontal=True)

with st.form("report"):
    entered = {}
    for panel, tests in PANELS.items():
        with st.expander(panel):
            cols = st.columns(2)
            entered[panel] = {}
            for i, (name, ranges) in enumerate(tests.items()):
                low, high = get_range(ranges, age, sex)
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
        show_results(filled, age, sex)

st.divider()
st.caption(
    "⚠️ This is a learning tool. It does not diagnose disease, and food ideas are general only. "
    "Always consult a doctor. For severe pain, breathing difficulty, or fainting, get emergency care immediately."
)
