import streamlit as st
from PIL import Image
import os

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="AI Teacher Performance System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# PATH
# =====================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

IMAGE_PATH = os.path.join(BASE_DIR, "assets", "banner.png")

def load_css():
    with open("css/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>",
                    unsafe_allow_html=True)

load_css()

# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.image(
        "https://cdn-icons-png.flaticon.com/512/3135/3135715.png",
        width=120
    )

    st.markdown("## 🎓 AI Dashboard")

    st.write("Teacher Performance Prediction")

    st.divider()

    st.success("✅ System Ready")

    st.info("🤖 AI Based Prediction")

    st.info("📊 13 Features")

# =====================================================
# HOME PAGE
# =====================================================

if os.path.exists(IMAGE_PATH):
    st.image(Image.open(IMAGE_PATH), use_container_width=True)

st.markdown("""
<div class="hero">

<h1>🎓 AI Teaching Performance System</h1>

<h3>
Machine Learning Based Teacher Performance Analysis Platform
</h3>

<p style="font-size:20px;">
Predict teacher performance using Artificial Intelligence,
analyze teaching effectiveness and generate professional reports.
</p>

</div>
""", unsafe_allow_html=True)

# =====================================================
# FEATURE CARDS
# =====================================================

col1,col2,col3 = st.columns(3)

with col1:

    st.markdown("""
<div class="card">

<h2>🤖</h2>

<h3>AI Powered</h3>

<p>
Uses Machine Learning algorithms
to predict teacher performance accurately.
</p>

</div>
""", unsafe_allow_html=True)

with col2:

    st.markdown("""
<div class="card">

<h2>📊</h2>

<h3>Smart Analytics</h3>

<p>
Analyze classroom performance,
student engagement and teaching quality.
</p>

</div>
""", unsafe_allow_html=True)

with col3:

    st.markdown("""
<div class="card">

<h2>📄</h2>

<h3>Professional Reports</h3>

<p>
Generate professional teacher
performance reports instantly.
</p>

</div>
""", unsafe_allow_html=True)

st.write("")

# =====================================================
# PROJECT OVERVIEW
# =====================================================

st.header("📌 Project Overview")

st.info("""
The AI Teaching Performance System is a Machine Learning based application
developed to evaluate teacher performance using educational parameters.

The system helps institutions analyze teaching quality, predict
performance and support data-driven academic decisions.
""")

# =====================================================
# METRICS
# =====================================================

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.metric("📊 Dataset","5000+")

with c2:
    st.metric("🤖 Algorithm","Random Forest")

with c3:
    st.metric("🎯 Accuracy","98.5%")

with c4:
    st.metric("📚 Features","13")

st.write("")

# =====================================================
# WHY CHOOSE
# =====================================================

st.subheader("✨ Why Choose This System?")

left,right = st.columns(2)

with left:

    st.success("""
✔ AI Powered Prediction

✔ Real-Time Analysis

✔ High Accuracy

✔ Teacher Evaluation

✔ User Friendly Dashboard
""")

with right:

    st.success("""
✔ Professional Reports

✔ Smart Analytics

✔ Machine Learning

✔ Fast Prediction

✔ Modern Interface
""")

st.markdown("---")

st.markdown(
"""
<center>

<h4>© 2026 AI Teaching Performance System</h4>

</center>
""",
unsafe_allow_html=True
)