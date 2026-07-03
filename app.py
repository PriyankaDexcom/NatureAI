import streamlit as st

from orchestrator import generate_growth_plan

from dotenv import load_dotenv

load_dotenv()

st.title("🌱 NurtureAI")

age = st.number_input("Age",8,15)

grade = st.text_input("Grade")

interests = st.text_area("Interests")

strengths = st.text_area("Strengths")

needs = st.text_area("Needs Improvement")

if st.button("Generate Growth Plan"):

    profile={

        "age":age,

        "grade":grade,

        "interests":interests,

        "strengths":strengths,

        "needs":needs

    }

    result=generate_growth_plan(profile)

    st.header("📚 Curriculum")

    st.write(result["curriculum"])

    st.header("⭐ Activities")

    st.write(result["activities"])

    st.header("📅 One Month Plan")

    st.write(result["plan"])