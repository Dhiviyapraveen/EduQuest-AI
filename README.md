# EduQuest AI — Concept Clarity Tutor

A lightweight Streamlit app that demonstrates a personalized tutoring workflow:
- Dynamic concept breakdown (definition → example → real-world use)
- Level selection (10 / 15 / college)
- Short quiz generation
- Micro learning path
- Short learning report and understanding analysis

## Setup & Run

1. Requires Python 3.8+.
2. Install dependencies:
```
pip install -r requirements.txt
```
3. Provide your OpenAI API key:
- Option A: set environment variable `OPENAI_API_KEY`
- Option B: enter the key in the app sidebar

4. Run the app:
```
streamlit run streamlit_app.py
```

## Notes
- This project uses the OpenAI API — costs may apply.
- Model name can be changed in the sidebar. If the chosen model is unavailable for your account, switch to a model you have access to.

Files included:
- `streamlit_app.py` — main Streamlit app
- `utils.py` — OpenAI wrapper and tutoring logic
- `prompts.py` — prompt templates
- `sample_data/concepts.json` — (optional example file)
- `requirements.txt`, `README.md`

Enjoy! 🎓
