import streamlit as st
import os
import json
from prompts import TEMPLATES
from utils import EduQuest

st.set_page_config(page_title="EduQuest AI — Concept Tutor", layout="wide")

st.title("🎓 EduQuest AI — Concept Clarity Tutor")
st.caption("Ask anything, learn your way — dynamic explanations, quizzes and a personalised micro-path.")

# API key input
st.sidebar.header("OpenAI API")
api_key = st.sidebar.text_input("Enter OpenAI API key (or set OPENAI_API_KEY env var)", type="password")
if not api_key:
    api_key = os.getenv("OPENAI_API_KEY", "")

model = st.sidebar.selectbox("Model", options=["gpt-4o-mini","gpt-4o","gpt-4"], index=0)
st.sidebar.markdown("Tip: set your API key in an environment variable `OPENAI_API_KEY` to avoid retyping.")

# Initialize tutor
tutor = EduQuest(api_key=api_key, model=model)

with st.form("teach_form"):
    col1, col2 = st.columns([2,1])
    with col1:
        concept = st.text_area("Enter the concept you want to learn (e.g. 'Fourier Transform')", height=120)
        level = st.selectbox("Explain like I'm", options=["10-year-old","15-year-old","college student"])
        extra_context = st.text_area("Tell me what you already know (optional)", height=80)
    with col2:
        st.markdown("**Options**")
        show_quiz = st.checkbox("Generate a short quiz", value=True)
        show_path = st.checkbox("Create a micro learning path", value=True)
        submit = st.form_submit_button("Teach me!")

if submit:
    if not api_key:
        st.error("OpenAI API key is required. Provide it in the sidebar or set OPENAI_API_KEY.")
    elif not concept.strip():
        st.error("Please enter a concept.")
    else:
        with st.spinner("Generating your personalised lesson..."):
            lesson = tutor.explain_concept(concept=concept, level=level, context=extra_context)
            st.subheader("🔎 Concept Breakdown")
            st.markdown(lesson.get("explanation", "No explanation generated."))

            if show_quiz:
                st.subheader("📝 Quick Quiz")
                for i,q in enumerate(lesson.get("quiz", []), start=1):
                    st.markdown(f"**Q{i}. {q['question']}**")
                    if "options" in q:
                        for opt in q["options"]:
                            st.markdown(f"- {opt}")
                if st.button("Show Answers"):
                    st.markdown("**Answers:**")
                    for i,q in enumerate(lesson.get("quiz", []), start=1):
                        st.markdown(f"- Q{i}: {q.get('answer','(no answer)')}")

            if show_path:
                st.subheader("🛣️ Micro Learning Path")
                for step in lesson.get("path", []):
                    st.markdown(f"- **{step.get('title','Step')}** — {step.get('desc','')}")

            st.subheader("✅ Learning Report (what you understood / review)")
            st.markdown(lesson.get("report","(report not available)"))

        st.info("You can refine the lesson by adding what you understood in the 'What I learned' box below.")
        with st.form("feedback_form"):
            user_understood = st.text_area("What I learned (write 1-3 sentences)", height=80)
            submit_fb = st.form_submit_button("Analyze my understanding")
        if submit_fb and user_understood.strip():
            with st.spinner("Checking understanding and gaps..."):
                analysis = tutor.analyze_understanding(concept=concept, user_text=user_understood)
                st.subheader("🧭 Understanding Analysis")
                st.markdown(analysis.get("analysis",""))
                st.subheader("🩺 Recommended Focus Areas")
                for item in analysis.get("gaps", []):
                    st.markdown(f"- {item}")
