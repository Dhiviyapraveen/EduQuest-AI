import streamlit as st
import os
import json
from prompts import TEMPLATES
from utils import EduQuest

st.set_page_config(page_title="EduQuest AI — Concept Tutor", layout="wide", page_icon="🎓")

st.title("🎓 EduQuest AI — Concept Clarity Tutor")
st.caption("Ask anything, learn your way — dynamic explanations, quizzes and a personalised micro-path.")

# API key input
st.sidebar.header("🔑 Google Gemini API")
api_key = st.sidebar.text_input("Enter Gemini API key (or set GEMINI_API_KEY env var)", type="password", value="AIzaSyBPkBJnRpMu4aMcv_r1z928vEChRdX3WCY")
if not api_key:
    api_key = os.getenv("GEMINI_API_KEY", "")

model = st.sidebar.selectbox("Model", options=[
    "gemini-2.5-flash",
    "gemini-2.0-flash",
    "gemini-2.5-pro",
    "gemini-pro-latest",
    "learnlm-2.0-flash-experimental"
], index=0)
st.sidebar.markdown("💡 **LearnLM** is specifically optimized for educational tasks!")
st.sidebar.markdown("**Tip:** set your API key in an environment variable `GEMINI_API_KEY` to avoid retyping.")
st.sidebar.markdown("---")
st.sidebar.markdown("### 💡 About EduQuest AI")
st.sidebar.markdown("- **Dynamic Concept Breakdown**: Definition → Example → Real-world use")
st.sidebar.markdown("- **Level Selection**: Explain like I'm 10/15/college student")
st.sidebar.markdown("- **Smart Quiz Generator**: Auto-generates quizzes from confusion areas")
st.sidebar.markdown("- **Learning Report**: Summary of understanding & review areas")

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
        st.error("⚠️ Gemini API key is required. Provide it in the sidebar or set GEMINI_API_KEY environment variable.")
    elif not concept.strip():
        st.error("⚠️ Please enter a concept to learn.")
    else:
        with st.spinner("🧠 Generating your personalised lesson..."):
            lesson = tutor.explain_concept(concept=concept, level=level, context=extra_context)
            
            if "error" in lesson:
                st.error(f"Error: {lesson['error']}")
            else:
                st.subheader("🔎 Concept Breakdown")
                st.markdown(lesson.get("explanation", "No explanation generated."))

                if show_quiz and lesson.get("quiz"):
                    st.subheader("📝 Quick Quiz")
                    for i, q in enumerate(lesson.get("quiz", []), start=1):
                        st.markdown(f"**Q{i}. {q.get('question', 'No question')}**")
                        if "options" in q and q["options"]:
                            for opt in q["options"]:
                                st.markdown(f"  - {opt}")
                    
                    with st.expander("🔍 Show Answers"):
                        for i, q in enumerate(lesson.get("quiz", []), start=1):
                            st.markdown(f"**Q{i} Answer:** {q.get('answer', '(no answer)')}")

                if show_path and lesson.get("path"):
                    st.subheader("🛣️ Micro Learning Path")
                    for idx, step in enumerate(lesson.get("path", []), start=1):
                        st.markdown(f"{idx}. **{step.get('title', 'Step')}** — {step.get('desc', '')}")

                st.subheader("✅ Learning Report")
                st.info(lesson.get("report", "(report not available)"))

        st.markdown("---")
        st.subheader("🧭 Refine Your Understanding")
        st.info("💡 You can refine the lesson by sharing what you learned below. The AI will analyze your understanding and identify any gaps.")
        
        with st.form("feedback_form"):
            user_understood = st.text_area("What I learned (write 1-3 sentences)", height=100, placeholder="Explain the concept in your own words...")
            submit_fb = st.form_submit_button("🔍 Analyze my understanding")
        
        if submit_fb and user_understood.strip():
            with st.spinner("🩺 Analyzing your understanding and identifying gaps..."):
                analysis = tutor.analyze_understanding(concept=concept, user_text=user_understood)
                st.subheader("🧭 Understanding Analysis")
                st.markdown(analysis.get("analysis", "No analysis available."))
                
                if analysis.get("gaps"):
                    st.subheader("🩺 Recommended Focus Areas")
                    for item in analysis.get("gaps", []):
                        st.markdown(f"- {item}")
