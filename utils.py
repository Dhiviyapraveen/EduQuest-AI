import google.generativeai as genai
import os, json
from prompts import TEMPLATES

class EduQuest:
    def __init__(self, api_key: str, model: str = "gemini-2.5-flash"):
        self.api_key = api_key
        self.model_name = model
        if api_key:
            genai.configure(api_key=api_key)

    def _call_gemini(self, prompt: str, temperature: float = 0.2, max_tokens: int = 2048):
        if not self.api_key:
            raise ValueError("Gemini API key not set.")
        
        generation_config = genai.GenerationConfig(
            temperature=temperature,
            max_output_tokens=max_tokens,
        )
        
        model = genai.GenerativeModel(
            model_name=self.model_name,
            generation_config=generation_config
        )
        
        system_instruction = "You are a helpful, friendly, and concise tutoring assistant specialized in explaining complex concepts in simple terms."
        full_prompt = f"{system_instruction}\n\n{prompt}"
        
        response = model.generate_content(full_prompt)
        return response.text

    def explain_concept(self, concept: str, level: str, context: str = "") -> dict:
        # Explanation
        p = TEMPLATES["explain"].format(concept=concept, level=level, context=context)
        try:
            raw = self._call_gemini(p, max_tokens=2048)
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
                # Find matching closing brace
                end = raw.rfind('}')
                if end != -1:
                    parsed = json.loads(raw[start:end+1])
                    explanation = parsed.get("explanation", raw)
                    activities = parsed.get("activities", [])
                    short_summary = parsed.get("short_summary", "")
        except Exception:
            # fallback: put raw under explanation
            explanation = raw

        # Quiz
        q_prompt = TEMPLATES["quiz"].format(concept=concept)
        try:
            qraw = self._call_gemini(q_prompt, max_tokens=1500)
            q_start = qraw.find('[')
            quiz = []
            if q_start != -1:
                q_end = qraw.rfind(']')
                if q_end != -1:
                    quiz = json.loads(qraw[q_start:q_end+1])
            else:
                quiz = [{"question": qraw}]
        except Exception as e:
            quiz = [{"question": f"Could not generate quiz: {str(e)}"}]

        # Path
        path_prompt = TEMPLATES["path"].format(concept=concept, level=level)
        try:
            praw = self._call_gemini(path_prompt, max_tokens=1500)
            p_start = praw.find('[')
            path = []
            if p_start != -1:
                p_end = praw.rfind(']')
                if p_end != -1:
                    path = json.loads(praw[p_start:p_end+1])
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
            raw = self._call_gemini(p, max_tokens=1500)
            # try to parse JSON
            start = raw.find('{')
            if start != -1:
                end = raw.rfind('}')
                if end != -1:
                    parsed = json.loads(raw[start:end+1])
                    return parsed
            else:
                return {"analysis": raw, "gaps": []}
        except Exception as e:
            return {"analysis": str(e), "gaps": []}
