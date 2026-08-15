import streamlit as st

# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="AI Teacher Performance Prediction System",
    page_icon="🎓",
    layout="wide"
)

# ================= LOAD CSS =================

def load_css():
    with open("css/style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# ================= BANNER =================

st.image(
    "assets/banner.png",
    use_container_width=True
)

st.write("")

st.markdown("""
<div style="
background:linear-gradient(135deg,#ffffff,#f8fbff);
padding:55px 50px;
border-radius:25px;
box-shadow:0 12px 30px rgba(0,0,0,.08);
text-align:center;
margin-bottom:40px;
border:1px solid #E8EEF7;
">

<h1 style="
font-size:44px;
font-weight:700;
color:#12355B;
margin-bottom:15px;">

🎓 AI Teacher Performance Prediction System

</h1>

<h3 style="
color:#2563EB;
font-weight:600;
margin-bottom:25px;
font-size:24px;">

Machine Learning Based Educational Analytics Platform

</h3>

<div style="
max-width:850px;
margin:auto;">

<p style="
font-size:18px;
line-height:1.9;
color:#555;
text-align:center;
margin-bottom:35px;">

Predict teacher performance using Artificial Intelligence, analyze teaching effectiveness, generate professional reports, and improve educational quality through intelligent educational analytics.

</p>

</div>

<div style="
display:flex;
justify-content:center;
gap:20px;
flex-wrap:wrap;">

<div style="
background:#EFF6FF;
padding:12px 22px;
border-radius:30px;
font-weight:600;
color:#2563EB;">
🤖 AI Powered
</div>

<div style="
background:#EFF6FF;
padding:12px 22px;
border-radius:30px;
font-weight:600;
color:#2563EB;">
📊 Analytics Dashboard
</div>

<div style="
background:#EFF6FF;
padding:12px 22px;
border-radius:30px;
font-weight:600;
color:#2563EB;">
📄 PDF Reports
</div>

<div style="
background:#EFF6FF;
padding:12px 22px;
border-radius:30px;
font-weight:600;
color:#2563EB;">
⚡ Instant Prediction
</div>

</div>

</div>
""", unsafe_allow_html=True)

# ================= DASHBOARD OVERVIEW =================

st.markdown("""
<h2 style="
color:#12355B;
text-align:center;
margin-bottom:25px;
">

📊 Dashboard Overview

</h2>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "🤖 AI Model",
        "Random Forest",
        "Regression"
    )

with col2:
    st.metric(
        "📚 Features",
        "13",
        "Input Parameters"
    )

with col3:
    st.metric(
        "🎯 Prediction",
        "0 - 100",
        "Performance Score"
    )

with col4:
    st.metric(
        "⚡ Speed",
        "< 1 sec",
        "Real-Time"
    )

st.markdown("<br>", unsafe_allow_html=True)
# =====================================================
# ⭐ SYSTEM HIGHLIGHTS
# =====================================================

st.markdown("""
<h2 style="
text-align:center;
color:#12355B;
font-size:34px;
font-weight:700;
margin-top:20px;
margin-bottom:35px;">
✨ System Highlights
</h2>
""", unsafe_allow_html=True)

highlights = [

("🤖","AI Powered",
"Uses Machine Learning to predict teacher performance accurately and efficiently."),

("📊","Smart Analytics",
"Provides detailed educational insights with interactive dashboards and visual reports."),

("📄","Professional Reports",
"Automatically generates organized PDF reports with predictions and recommendations.")

]

cols = st.columns(3,gap="large")

for col,(icon,title,desc) in zip(cols,highlights):

    with col:

        st.markdown(f"""
<div style="
background:white;
border-radius:22px;
padding:28px;
min-height:320px;
display:flex;
flex-direction:column;
justify-content:flex-start;
align-items:center;
text-align:center;
box-shadow:0 8px 25px rgba(0,0,0,.08);
border:1px solid #E9EEF6;
overflow-wrap:break-word;
">

<div style="
width:75px;
height:75px;
border-radius:50%;
background:#EFF6FF;
display:flex;
justify-content:center;
align-items:center;
font-size:34px;
margin-bottom:20px;">

{icon}

</div>

<h3 style="
color:#12355B;
margin-bottom:15px;
font-size:23px;">

{title}

</h3>

<p style="
font-size:16px;
line-height:1.8;
color:#666;
max-width:95%;
margin:auto;
">

{desc}

</p>

</div>
""",unsafe_allow_html=True)

st.markdown("<br><br>",unsafe_allow_html=True)

# =====================================================
# 📌 PROJECT OVERVIEW
# =====================================================

st.markdown("""
<h2 style="
text-align:center;
color:#12355B;
font-size:34px;
font-weight:700;
margin-bottom:35px;">
📌 Project Overview
</h2>
""",unsafe_allow_html=True)

left,right = st.columns([2.2,1],gap="large")

with left:

    st.markdown("""
<div style="
background:white;
padding:35px;
border-radius:22px;
box-shadow:0 10px 25px rgba(0,0,0,.08);
border-left:6px solid #2563EB;
min-height:430px;
">

<h2 style="
color:#12355B;
margin-bottom:20px;">

🎓 AI Teacher Performance Prediction System

</h2>

<p style="
font-size:17px;
line-height:1.9;
color:#555;
text-align:justify;
">

The AI Teacher Performance Prediction System uses Machine Learning to analyze educational data and predict teacher performance accurately.

It evaluates classroom engagement, teaching effectiveness, assessment quality, instructional practices, technology adoption, and other educational parameters.

The system helps educational institutions improve teaching quality, support informed decision-making, and automate performance evaluation using Artificial Intelligence.

</p>

</div>

""",unsafe_allow_html=True)

with right:

    st.markdown("""
<div style="
background:white;
padding:28px;
border-radius:22px;
box-shadow:0 10px 25px rgba(0,0,0,.08);
min-height:430px;
">

<h3 style="
text-align:center;
color:#12355B;
margin-bottom:25px;">

🚀 Quick Facts

</h3>

<div style="background:#F4F8FF;padding:15px;border-radius:12px;margin-bottom:15px;">
<b>🤖 Model</b><br>
Random Forest
</div>

<div style="background:#F4F8FF;padding:15px;border-radius:12px;margin-bottom:15px;">
<b>📚 Features</b><br>
13 Input Parameters
</div>

<div style="background:#F4F8FF;padding:15px;border-radius:12px;margin-bottom:15px;">
<b>⚡ Speed</b><br>
Less than 1 Second
</div>

<div style="background:#F4F8FF;padding:15px;border-radius:12px;">
<b>📄 Output</b><br>
Prediction & PDF Report
</div>

</div>
""",unsafe_allow_html=True)

st.markdown("<br><br>",unsafe_allow_html=True)

# ==========================================================
# ✨ KEY FEATURES
# ==========================================================

st.markdown("""
<h2 style="
text-align:center;
color:#12355B;
font-size:34px;
font-weight:700;
margin-bottom:35px;">
✨ Key Features
</h2>
""", unsafe_allow_html=True)

features = [
    ("🤖", "AI Prediction", "#2563EB",
     "Predict teacher performance using an optimized Random Forest model with high accuracy."),
    ("📊", "Interactive Analytics", "#0EA5E9",
     "Visualize educational insights through an intuitive dashboard and charts."),
    ("📄", "Professional Reports", "#10B981",
     "Generate downloadable PDF reports with predictions and recommendations."),
    ("⚡", "Real-Time Results", "#F59E0B",
     "Instant prediction results with fast model execution.")
]

col1, col2 = st.columns(2, gap="large")
cards = [col1, col1, col2, col2]

for i, (icon, title, color, desc) in enumerate(features):
    with cards[i]:
        st.markdown(f"""
<div style="
background:white;
padding:28px;
border-radius:20px;
margin-bottom:20px;
box-shadow:0 8px 20px rgba(0,0,0,.08);
border-left:6px solid {color};
display:flex;
align-items:flex-start;
">

<div style="
width:60px;
height:60px;
background:{color};
border-radius:50%;
display:flex;
justify-content:center;
align-items:center;
font-size:28px;
color:white;
margin-right:20px;
flex-shrink:0;
">
{icon}
</div>

<div>
<h3 style="
margin:0;
color:#12355B;
font-size:22px;
">
{title}
</h3>

<p style="
margin-top:10px;
font-size:16px;
line-height:1.8;
color:#555;
">
{desc}
</p>

</div>

</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================================
# 🚀 SYSTEM MODULES
# ==========================================================

st.markdown("""
<h2 style="
text-align:center;
color:#12355B;
font-size:34px;
font-weight:700;
margin-bottom:35px;">
🚀 System Modules
</h2>
""", unsafe_allow_html=True)

modules = [
    (
        "🎯 Prediction Module",
        "#2563EB",
        [
            "Teacher Information",
            "Educational Parameters",
            "AI Prediction",
            "Performance Score",
            "PDF Report Generation"
        ]
    ),
    (
        "📈 Analytics Module",
        "#10B981",
        [
            "Interactive Dashboard",
            "Feature Importance",
            "Prediction Analysis",
            "Model Insights",
            "Performance Monitoring"
        ]
    )
]

left, right = st.columns(2, gap="large")

for column, module in zip([left, right], modules):

    title, color, items = module

    html = ""

    for item in items:
        html += f"""
<div style="
display:flex;
align-items:center;
margin-bottom:14px;
">

<span style="
color:{color};
font-size:18px;
margin-right:10px;">
✔
</span>

<span style="
font-size:16px;
color:#555;">
{item}
</span>

</div>
"""

    with column:

        st.markdown(f"""
<div style="
background:white;
padding:30px;
border-radius:22px;
box-shadow:0 10px 25px rgba(0,0,0,.08);
border-top:6px solid {color};
min-height:360px;
">

<h3 style="
color:#12355B;
margin-bottom:20px;
text-align:center;
">
{title}
</h3>

{html}

</div>
""", unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# ==========================================================
# 🌟 WHY CHOOSE THIS SYSTEM
# ==========================================================

st.markdown("""
<h2 style="
text-align:center;
color:#12355B;
font-size:34px;
font-weight:700;
margin-bottom:35px;">
🌟 Why Choose This System
</h2>
""", unsafe_allow_html=True)

advantages = [

("🤖","AI Powered","Uses Machine Learning algorithms for highly accurate teacher performance prediction."),

("⚡","Fast Prediction","Predicts results instantly in less than one second."),

("📊","Smart Dashboard","Provides interactive educational analytics with visual insights."),

("📄","Professional Reports","Automatically generates downloadable PDF reports.")

]

cols = st.columns(4,gap="medium")

for col,(icon,title,desc) in zip(cols,advantages):

    with col:

        st.markdown(f"""
<div style="
background:white;
padding:25px;
border-radius:20px;
min-height:250px;
box-shadow:0 8px 20px rgba(0,0,0,.08);
text-align:center;
display:flex;
flex-direction:column;
justify-content:flex-start;
align-items:center;
">

<div style="
width:70px;
height:70px;
background:#2563EB;
color:white;
border-radius:50%;
display:flex;
justify-content:center;
align-items:center;
font-size:34px;
margin-bottom:20px;">

{icon}

</div>

<h3 style="
color:#12355B;
margin-bottom:15px;
font-size:22px;">

{title}

</h3>

<p style="
font-size:16px;
line-height:1.8;
color:#666;
max-width:95%;
">

{desc}

</p>

</div>
""",unsafe_allow_html=True)

st.markdown("<br><br>",unsafe_allow_html=True)

# ==========================================================
# 💻 TECHNOLOGY STACK
# ==========================================================

st.markdown("""
<h2 style="
text-align:center;
color:#12355B;
font-size:34px;
font-weight:700;
margin-bottom:35px;">
💻 Technology Stack
</h2>
""", unsafe_allow_html=True)

tech = [

("🐍","Programming","#2563EB",
["Python","Pandas","NumPy","Pickle","ReportLab"]),

("🤖","Machine Learning","#10B981",
["Scikit-Learn","Random Forest","Regression","Feature Engineering","Prediction"]),

("📊","Framework","#F59E0B",
["Streamlit","Interactive Dashboard","Charts","Analytics","PDF Reports"])

]

cols = st.columns(3,gap="large")

for col,data in zip(cols,tech):

    icon,title,color,items=data

    html=""

    for item in items:

        html+=f"""
<div style="
display:flex;
align-items:center;
margin-bottom:12px;">

<div style="
width:12px;
height:12px;
background:{color};
border-radius:50%;
margin-right:12px;">
</div>

<span style="
font-size:16px;
color:#555;">
{item}
</span>

</div>
"""

    with col:

        st.markdown(f"""
<div style="
background:white;
padding:28px;
border-radius:22px;
min-height:350px;
box-shadow:0 10px 25px rgba(0,0,0,.08);
border-top:6px solid {color};
">

<div style="
width:70px;
height:70px;
background:{color};
color:white;
font-size:32px;
display:flex;
justify-content:center;
align-items:center;
border-radius:50%;
margin:auto;
margin-bottom:20px;
">

{icon}

</div>

<h3 style="
text-align:center;
color:#12355B;
margin-bottom:25px;">

{title}

</h3>

{html}

</div>

""",unsafe_allow_html=True)

st.markdown("<br><br>",unsafe_allow_html=True)

# ==========================================================
# 🎯 PROJECT OBJECTIVES
# ==========================================================

st.markdown("""
<h2 style="
text-align:center;
color:#12355B;
font-size:34px;
font-weight:700;
margin-bottom:35px;">
🎯 Project Objectives
</h2>
""", unsafe_allow_html=True)

left,right = st.columns([2,1],gap="large")

with left:

    st.markdown("""
<div style="
background:white;
padding:35px;
border-radius:22px;
box-shadow:0 10px 25px rgba(0,0,0,.08);
min-height:360px;
">

<h3 style="
color:#12355B;
margin-bottom:25px;">
🚀 Our Objectives
</h3>

<ul style="
font-size:17px;
line-height:2;
color:#555;
padding-left:20px;">

<li>Predict teacher performance accurately using Artificial Intelligence.</li>

<li>Provide educational insights through Machine Learning.</li>

<li>Support institutions in academic decision making.</li>

<li>Generate automated PDF reports.</li>

<li>Improve teaching effectiveness using educational analytics.</li>

<li>Create an interactive and user-friendly dashboard.</li>

</ul>

</div>
""",unsafe_allow_html=True)

with right:

    st.markdown("""
<div style="
background:linear-gradient(135deg,#2563EB,#3B82F6);
padding:35px;
border-radius:22px;
color:white;
text-align:center;
min-height:360px;
display:flex;
flex-direction:column;
justify-content:center;
">

<div style="font-size:70px;">
🎓
</div>

<h2>
AI Powered
</h2>

<p style="
font-size:18px;
line-height:1.8;
margin-top:15px;">

Educational Analytics

<br><br>

Machine Learning

<br><br>

Smart Decision Support

</p>

</div>
""",unsafe_allow_html=True)

st.markdown("<br><br>",unsafe_allow_html=True)

# ==========================================================
# ⚙ SYSTEM WORKFLOW
# ==========================================================

st.markdown("""
<h2 style="
text-align:center;
color:#12355B;
font-size:34px;
font-weight:700;
margin-bottom:35px;">
⚙️ System Workflow
</h2>
""",unsafe_allow_html=True)

workflow = [

("1","📊","Input Teacher Data"),

("2","⚙️","Data Processing"),

("3","🤖","AI Prediction"),

("4","📄","Generate Report")

]

cols = st.columns(4)

for col,(step,icon,title) in zip(cols,workflow):

    with col:

        st.markdown(f"""
<div style="
background:white;
padding:28px;
border-radius:20px;
box-shadow:0 8px 20px rgba(0,0,0,.08);
text-align:center;
min-height:230px;
">

<div style="
width:45px;
height:45px;
background:#2563EB;
color:white;
border-radius:50%;
display:flex;
justify-content:center;
align-items:center;
margin:auto;
font-weight:bold;
margin-bottom:18px;">
{step}
</div>

<div style="
font-size:42px;
margin-bottom:18px;">
{icon}
</div>

<h4 style="
color:#12355B;">
{title}
</h4>

</div>
""",unsafe_allow_html=True)

st.markdown("<br><br>",unsafe_allow_html=True)

# ==========================================================
# 📈 PROJECT STATISTICS
# ==========================================================

st.markdown("""
<h2 style="
text-align:center;
color:#12355B;
font-size:34px;
font-weight:700;
margin-bottom:35px;">
📈 Project Statistics
</h2>
""",unsafe_allow_html=True)

c1,c2,c3,c4 = st.columns(4)

stats = [

("🤖","AI Model","Random Forest"),

("📚","Features","13 Inputs"),

("⚡","Prediction","< 1 sec"),

("📄","Reports","PDF Export")

]

for col,(icon,title,value) in zip([c1,c2,c3,c4],stats):

    with col:

        st.markdown(f"""
<div style="
background:white;
padding:25px;
border-radius:18px;
box-shadow:0 8px 20px rgba(0,0,0,.08);
text-align:center;
min-height:180px;
">

<div style="
font-size:40px;
margin-bottom:12px;">
{icon}
</div>

<h4 style="
color:#12355B;">
{title}
</h4>

<h2 style="
color:#2563EB;">
{value}
</h2>

</div>
""",unsafe_allow_html=True)

st.markdown("<br><br>",unsafe_allow_html=True)

# ==========================================================
# FOOTER
# ==========================================================

st.markdown("""
<div style="
background:linear-gradient(135deg,#12355B,#2563EB);
padding:45px;
border-radius:25px;
text-align:center;
color:white;
">

<h2 style="
margin-bottom:15px;">
🎓 AI Teacher Performance Prediction System
</h2>

<p style="
font-size:18px;
line-height:1.8;
max-width:800px;
margin:auto;
">

Empowering educational institutions with Artificial Intelligence, Machine Learning, interactive dashboards, and professional reporting for better academic decision-making.

</p>

<hr style="
margin:30px 0;
border:1px solid rgba(255,255,255,.25);
">

<div style="
display:flex;
justify-content:center;
gap:25px;
flex-wrap:wrap;
font-size:17px;
">

<span>🐍 Python</span>

<span>🤖 Scikit-Learn</span>

<span>📊 Streamlit</span>

<span>📄 ReportLab</span>

<span>📈 Pandas</span>

<span>🔢 NumPy</span>

</div>

<p style="
margin-top:30px;
font-size:15px;
opacity:.85;">

© 2026 AI Teacher Performance Prediction System

</p>

</div>
""",unsafe_allow_html=True)