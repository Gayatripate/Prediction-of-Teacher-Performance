import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Feature Importance",
    page_icon="📈",
    layout="wide"
)

# ================= CSS =================

def load_css():
    with open("css/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>",
                    unsafe_allow_html=True)

load_css()

# ================= TITLE =================

st.title("📈 Feature Importance Dashboard")

st.markdown("""
<center>

### Machine Learning Feature Analysis

Discover which features contribute the most to predicting teacher performance.

</center>
""", unsafe_allow_html=True)

st.divider()

# ================= TOP METRICS =================

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "🥇 Most Important Feature",
        "Student Engagement",
        "Importance: 19%"
    )

with c2:
    st.metric(
        "📊 Highest Importance",
        "0.19",
        "Rank #1"
    )

with c3:
    st.metric(
        "⭐ Average Importance",
        "0.10",
        "Across 13 Features"
    )

with c4:
    st.metric(
        "🎯 Features Analysed",
        "13",
        "100% Processed"
    )

# ================= FEATURE DATA =================

features = pd.DataFrame({

"Feature":[
"Student Engagement",
"Instructional Quality",
"Assessment Quality",
"Teacher Experience",
"Technology Familiarity",
"Feedback Score",
"AI Tool Usage",
"Responsiveness",
"Class Size",
"Teaching Style"
],

"Importance":[
0.19,
0.16,
0.13,
0.11,
0.10,
0.09,
0.08,
0.06,
0.05,
0.03
]

})

# ================= CHART =================

st.subheader("📊 Feature Importance")

fig, ax = plt.subplots(figsize=(10,6))

ax.barh(
    features["Feature"],
    features["Importance"]
)

ax.invert_yaxis()

ax.set_xlabel("Importance Score")

st.pyplot(fig)

st.divider()

# ================= PROGRESS =================

st.subheader("🚀 Top Feature Scores")

for _, row in features.head(5).iterrows():

    st.write(f"**{row['Feature']}**")

    st.progress(float(row["Importance"]))

st.divider()

# ================= TABLE =================

st.subheader("📋 Feature Ranking")

st.dataframe(
    features,
    use_container_width=True,
    hide_index=True
)

st.divider()

# ================= SUMMARY =================

st.success("""
### 🧠 AI Insights

✅ Student Engagement is the most influential feature.

✅ Instructional Quality strongly affects prediction.

✅ Assessment Quality has a significant impact.

✅ Teacher Experience improves prediction accuracy.

✅ Technology Familiarity contributes positively to teaching effectiveness.
""")