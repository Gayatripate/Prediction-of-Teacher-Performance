# ================= IMPORTS =================

import streamlit as st
import numpy as np
import pandas as pd
import pickle
import os

from datetime import datetime
from io import BytesIO


# ================= PDF IMPORTS =================

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER



# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="Teacher Performance Prediction",
    page_icon="🎯",
    layout="wide"
)

def load_css():
    with open("css/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>",
                    unsafe_allow_html=True)

load_css()



# ================= TITLE =================

st.title("🎯 Teacher Performance Prediction System")

st.write(
    "Enter teacher details to predict overall teaching performance using AI."
)


# ================= LOAD MODEL =================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)


MODEL_PATH = os.path.join(
    BASE_DIR,
    "model",
    "model.pkl"
)


try:

    with open(MODEL_PATH, "rb") as file:
        model = pickle.load(file)

except Exception as e:

    st.error(
        f"❌ Model loading failed: {e}"
    )

    st.stop()


with st.sidebar:

    st.markdown(
        """
        <h1 style="text-align:center;">
        👩‍🏫 AI Dashboard
        </h1>
        """,
        unsafe_allow_html=True
    )

    st.image(
        "https://cdn-icons-png.flaticon.com/512/6997/6997662.png",
        width=140
    )


    st.subheader("👩‍🏫 Teacher Details")


    teacher_name = st.text_input(
        "Teacher Name",
        "Dr. Anjali Sharma"
    )


    contact_no = st.text_input(
        "Contact Number",
        "+91 9876543210"
    )


    teacher_age = st.number_input(
        "Age",
        min_value=20,
        max_value=70,
        value=35
    )


    teacher_experience_sidebar = st.number_input(
        "Experience (Years)",
        min_value=0,
        max_value=50,
        value=10
    )


    education = st.text_input(
        "Education",
        "M.Tech Computer Science"
    )


    st.success(
        "🤖 Model Loaded Successfully"
    )


    st.write(
        "Version: 1.0"
    )

# ================= SESSION STATE =================


if "history" not in st.session_state:

    st.session_state["history"] = []


if "prediction_result" not in st.session_state:

    st.session_state["prediction_result"] = None


if "performance_level" not in st.session_state:

    st.session_state["performance_level"] = ""


if "recommendation" not in st.session_state:

    st.session_state["recommendation"] = ""


if "teacher_data" not in st.session_state:

    st.session_state["teacher_data"] = {}




# ================= PDF REPORT FUNCTION =================


def create_pdf_report(data, score, level, recommendation):


    buffer = BytesIO()


    doc = SimpleDocTemplate(
        buffer
    )


    styles = getSampleStyleSheet()


    title_style = styles["Title"]

    title_style.alignment = TA_CENTER


    story = []



    # Title

    story.append(
        Paragraph(
            "AI Teacher Performance Prediction System",
            title_style
        )
    )


    story.append(
        Spacer(
            1,
            15
        )
    )



    story.append(
        Paragraph(
            "<b>Teacher Performance Prediction Report</b>",
            styles["Heading2"]
        )
    )


    story.append(
        Spacer(
            1,
            15
        )
    )

    # Date Time

    story.append(
        Paragraph(
            f"<b>Date:</b> {datetime.now().strftime('%d-%m-%Y')}",
            styles["Normal"]
        )
    )


    story.append(
        Paragraph(
            f"<b>Time:</b> {datetime.now().strftime('%I:%M %p')}",
            styles["Normal"]
        )
    )


    story.append(
        Spacer(
            1,
            15
        )
    )



    # Teacher Details

    story.append(
        Paragraph(
            "Teacher Details",
            styles["Heading2"]
        )
    )



    table_data = [
        [
            "Feature",
            "Value"
        ]
    ]



    for key, value in data.items():

        table_data.append(
            [
                key,
                str(value)
            ]
        )



    table = Table(
        table_data
    )



    table.setStyle(

        TableStyle(

            [

                (
                    "GRID",
                    (0,0),
                    (-1,-1),
                    1,
                    colors.black
                ),

                (
                    "BACKGROUND",
                    (0,0),
                    (-1,0),
                    colors.darkblue
                ),

                (
                    "TEXTCOLOR",
                    (0,0),
                    (-1,0),
                    colors.white
                )

            ]

        )

    )



    story.append(
        table
    )



    story.append(
        Spacer(
            1,
            20
        )
    )



    # Prediction Result

    story.append(
        Paragraph(
            "Prediction Summary",
            styles["Heading2"]
        )
    )


    story.append(
        Paragraph(
            f"<b>Predicted Teaching Score:</b> {score:.2f}",
            styles["Normal"]
        )
    )


    story.append(
        Paragraph(
            f"<b>Performance Level:</b> {level}",
            styles["Normal"]
        )
    )



    story.append(
        Spacer(
            1,
            15
        )
    )



    # Recommendation

    story.append(
        Paragraph(
            "AI Recommendation",
            styles["Heading2"]
        )
    )


    story.append(
        Paragraph(
            recommendation,
            styles["BodyText"]
        )
    )



    story.append(
        Spacer(
            1,
            20
        )
    )



    story.append(
        Paragraph(
            "<i>Generated using Streamlit and Machine Learning</i>",
            styles["Italic"]
        )
    )



    doc.build(
        story
    )



    pdf = buffer.getvalue()


    buffer.close()


    return pdf

# ================= INPUT FEATURES =================


st.subheader("👨‍🏫 Teacher Details")


col1, col2, col3 = st.columns(3)



# ================= COLUMN 1 =================


with col1:


    teacher_experience = st.number_input(

        "👩‍🏫 Teacher Experience (Years)",

        min_value=0,

        max_value=40,

        value=5

    )


    class_size = st.number_input(

        "🏫 Class Size",

        min_value=1,

        max_value=200,

        value=40

    )


    lesson_complexity = st.slider(

        "📖 Lesson Complexity",

        0,

        100,

        50

    )


    student_engagement = st.slider(

        "👥 Student Engagement",

        0,

        100,

        70

    )


    feedback_score = st.slider(

        "⭐ Feedback Score",

        0,

        100,

        75

    )




# ================= COLUMN 2 =================


with col2:


    interaction_count = st.number_input(

        "💬 Interaction Count",

        min_value=0,

        max_value=500,

        value=50

    )


    use_of_AI_tools = st.slider(

        "🤖 AI Tool Usage",

        0,

        100,

        60

    )


    teaching_style = st.selectbox(

        "🎓 Teaching Style",

        [

            "Traditional",

            "Interactive",

            "Practical"

        ]

    )



    # Convert teaching style into number

    if teaching_style == "Traditional":

        teaching_style_value = 0


    elif teaching_style == "Interactive":

        teaching_style_value = 1


    else:

        teaching_style_value = 2




    assessment_quality = st.slider(

        "📝 Assessment Quality",

        0,

        100,

        75

    )



    technology_familiarity = st.slider(

        "💻 Technology Familiarity",

        0,

        100,

        70

    )





# ================= COLUMN 3 =================


with col3:


    instructional_quality = st.slider(

        "📚 Instructional Quality",

        0,

        100,

        80

    )



    classroom_interaction_quality = st.slider(

        "🏫 Classroom Interaction Quality",

        0,

        100,

        75

    )



    responsiveness_to_students = st.slider(

        "🙋 Responsiveness To Students",

        0,

        100,

        80

    )



    st.success(

        """
✅ Total Features : 13

🤖 Machine Learning Model Loaded Successfully
"""

    )

st.divider()

# ================= PREDICTION =================


if st.button(
    "🚀 Predict Performance",
    use_container_width=True
):


    input_data = np.array(
        [[

            teacher_experience,
            class_size,
            lesson_complexity,
            student_engagement,
            feedback_score,
            interaction_count,
            use_of_AI_tools,
            teaching_style_value,
            assessment_quality,
            technology_familiarity,
            instructional_quality,
            classroom_interaction_quality,
            responsiveness_to_students

        ]]
    )


    try:

        prediction = model.predict(
            input_data
        )

        result = float(
            prediction[0]
        )


    except Exception as e:

        st.error(
            f"❌ Prediction Error: {e}"
        )

        st.stop()



    # ================= PERFORMANCE LEVEL =================


    if result >= 80:

        level = "Excellent ⭐⭐⭐⭐⭐"

        recommendation = (
            "Outstanding teaching performance. "
            "Continue innovative teaching methods."
        )


    elif result >= 60:

        level = "Good ⭐⭐⭐⭐"

        recommendation = (
            "Good teaching performance. "
            "Improve AI usage and interaction."
        )


    elif result >= 40:

        level = "Average ⭐⭐⭐"

        recommendation = (
            "Average performance. "
            "Focus on engagement and teaching quality."
        )


    else:

        level = "Needs Improvement ⭐⭐"

        recommendation = (
            "Performance needs improvement. "
            "Increase technology usage."
        )



    # ================= TEACHER DATA FOR PDF =================


    teacher_data = {


        "Teacher Name":
        teacher_name,


        "Contact Number":
        contact_no,


        "Age":
        teacher_age,


        "Education":
        education,


        "Teaching Experience":
        teacher_experience,


        "Class Size":
        class_size,


        "Student Engagement":
        student_engagement,


        "Feedback Score":
        feedback_score,


        "Teaching Style":
        teaching_style,


        "AI Tool Usage":
        use_of_AI_tools

    }



    # ================= SAVE SESSION =================


    st.session_state["prediction_result"] = result

    st.session_state["performance_level"] = level

    st.session_state["recommendation"] = recommendation

    st.session_state["teacher_data"] = teacher_data



    # ================= HISTORY =================


    history = {


        "Date & Time":
        datetime.now().strftime(
            "%d-%m-%Y %I:%M %p"
        ),


        "Teacher Name":
        teacher_name,


        "Predicted Score":
        round(result,2),


        "Performance":
        level

    }



    st.session_state["history"].append(
        history
    )


    st.success(
        "Prediction Generated Successfully ✅"
    )

  # ================= DISPLAY RESULT =================


if st.session_state["prediction_result"] is not None:


    result = st.session_state["prediction_result"]

    level = st.session_state["performance_level"]

    recommendation = st.session_state["recommendation"]



    st.success(
        "✅ Prediction Completed Successfully"
    )



    # ================= METRICS =================


    col1, col2 = st.columns(2)



    with col1:


        st.metric(

            "🎯 Predicted Teaching Score",

            f"{result:.2f}"

        )

    with col2:


        st.metric(

            "⭐ Performance Level",

            level

        )

    # ================= AI RECOMMENDATION =================

    st.subheader(
        "💡 AI Recommendation"
    )


    st.info(
        recommendation
    )

    # ================= PERFORMANCE SCORE =================


    st.subheader(
        "📈 Performance Score"
    )

    # Limit score between 0-100

    score = max(
        0,
        min(
            result,
            100
        )
    )


    st.progress(
        score / 100
    )


    st.write(

        f"### Overall Score: **{score:.2f}/100**"

    )

    # ================= CELEBRATION =================


    st.balloons()

# ================= PDF DOWNLOAD =================


if st.session_state["prediction_result"] is not None:


    result = st.session_state["prediction_result"]

    level = st.session_state["performance_level"]

    recommendation = st.session_state["recommendation"]

    teacher_data = st.session_state["teacher_data"]



    st.divider()



    st.subheader(
        "📄 Download Prediction Report"
    )



    pdf = create_pdf_report(

        teacher_data,

        result,

        level,

        recommendation

    )

    st.download_button(

        label="📥 Download PDF Report",

        data=pdf,

        file_name="Teacher_Performance_Report.pdf",

        mime="application/pdf",

        use_container_width=True

    )

# ================= PREDICTION HISTORY =================


st.divider()


st.subheader(
    "📜 Prediction History"
)



if len(st.session_state["history"]) > 0:


    history_df = pd.DataFrame(

        st.session_state["history"]

    )



    st.dataframe(

        history_df,

        use_container_width=True,

        hide_index=True

    )



    # ================= DOWNLOAD CSV =================


    csv = history_df.to_csv(

        index=False

    ).encode("utf-8")



    st.download_button(

        label="📥 Download History (CSV)",

        data=csv,

        file_name="Prediction_History.csv",

        mime="text/csv",

        use_container_width=True

    )



    # ================= CLEAR HISTORY =================


    if st.button(

        "🗑️ Clear History",

        use_container_width=True

    ):


        st.session_state["history"] = []


        st.success(

            "Prediction history cleared successfully."

        )


        st.rerun()



else:


    st.info(

        "No prediction history available.\n\n"

        "Make a prediction to see the history."

    )

# ================= FOOTER =================


st.divider()

st.markdown(
    """
    ### 🎓 AI Teacher Performance Prediction System

    Developed using **Python**, **Streamlit**, **Scikit-learn**,  
    **NumPy**, **Pandas**, and **ReportLab**.

    **Version:** 1.0

    © 2026 All Rights Reserved
    """
)

