import openai, os, json
from prompts import TEMPLATES

class EduQuest:
    def __init__(self, api_key: str, model: str = "gpt-4o-mini"):
        self.api_key = api_key
        self.model = model
        if api_key:
            openai.api_key = api_key

    def _call_openai(self, prompt: str, temperature: float = 0.2, max_tokens: int = 700):
        if not self.api_key:
            raise ValueError("OpenAI API key not set.")
        messages = [{"role":"system","content":"You are a helpful, concise tutoring assistant."},
                    {"role":"user","content": prompt}]
        resp = openai.ChatCompletion.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens
        )
        return resp["choices"][0]["message"]["content"]

    def explain_concept(self, concept: str, level: str, context: str = "") -> dict:
        # Explanation
        p = TEMPLATES["explain"].format(concept=concept, level=level, context=context)
        try:
            raw = self._call_openai(p)
        except Exception as e:
            return {"error": str(e)}
        # Try parse JSON from response
        explanation = raw
        activities = []
        short_summary = ""
        try:
            # Some models may emit JSON inside text — try to find JSON block
            start = raw.find('{')
            if start != -1:
                parsed = json.loads(raw[start:])
                explanation = parsed.get("explanation", raw)
                activities = parsed.get("activities", parsed.get("activities", []))
                short_summary = parsed.get("short_summary", parsed.get("short_summary",""))
        except Exception:
            # fallback: put raw under explanation
            explanation = raw

        # Quiz
        q_prompt = TEMPLATES["quiz"].format(concept=concept)
        try:
            qraw = self._call_openai(q_prompt)
            q_start = qraw.find('[')
            quiz = []
            if q_start != -1:
                quiz = json.loads(qraw[q_start:])
            else:
                quiz = [{"question": qraw}]
        except Exception:
            quiz = [{"question": "Could not generate quiz: model error."}]

        # Path
        path_prompt = TEMPLATES["path"].format(concept=concept, level=level)
        try:
            praw = self._call_openai(path_prompt)
            p_start = praw.find('[')
            path = []
            if p_start != -1:
                path = json.loads(praw[p_start:])
            else:
                path = [{"title":"Study","desc":praw}]
        except Exception:
            path = [{"title":"Error","desc":"Could not generate path."}]

        # Learning report (short summary)
        report = short_summary or ("Quick summary: " + (explanation[:400] + "...") if explanation else "")

        return {"explanation": explanation, "activities": activities, "quiz": quiz, "path": path, "report": report}

    def analyze_understanding(self, concept: str, user_text: str) -> dict:
        p = TEMPLATES["analyze"].format(concept=concept, user_text=user_text)
        try:
            raw = self._call_openai(p)
            # try to parse JSON
            start = raw.find('{')
            if start != -1:
                parsed = json.loads(raw[start:])
                return parsed
            else:
                return {"analysis": raw, "gaps": []}
        except Exception as e:
            return {"analysis": str(e), "gaps": []}
