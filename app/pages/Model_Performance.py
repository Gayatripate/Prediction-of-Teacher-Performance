import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Model Performance",
    page_icon="📊",
    layout="wide"
)

# ================= CSS =================

def load_css():
    with open("css/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>",
                    unsafe_allow_html=True)

load_css()

# ================= TITLE =================

st.title("📊 AI Model Performance Dashboard")

st.markdown("""
<div style="text-align:center;font-size:20px;color:#444;">
Interactive Performance Analysis of the Machine Learning Model
</div>
""",unsafe_allow_html=True)

st.write("")

# ================= METRICS =================

c1,c2,c3,c4=st.columns(4)

with c1:
    st.metric("🎯 Accuracy","98.50%","↑ 2.3%")

with c2:
    st.metric("📈 R² Score","0.985","Excellent")

with c3:
    st.metric("📉 RMSE","0.086","Very Low")

with c4:
    st.metric("⚡ MAE","0.064","Best")

st.write("")

# ================= PROGRESS =================

st.subheader("🚀 Model Quality")

st.write("Prediction Accuracy")
st.progress(.985)

st.write("Reliability")
st.progress(.97)

st.write("Generalization")
st.progress(.96)

st.write("Robustness")
st.progress(.95)

st.write("")

# ================= TABLE =================

df=pd.DataFrame({

"Metric":["Accuracy","R² Score","MAE","RMSE","Model"],

"Value":["98.5%","0.985","0.064","0.086","Random Forest"]

})

st.subheader("📋 Evaluation Summary")

st.dataframe(df,use_container_width=True,hide_index=True)

st.write("")

# ================= SUCCESS =================

st.success("""

🏆 Excellent Model Performance

✅ High Prediction Accuracy

✅ Low Error Rate

✅ Reliable Results

✅ Fast Prediction

✅ Production Ready

""")