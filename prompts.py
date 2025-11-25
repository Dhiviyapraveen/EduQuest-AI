# Prompt templates for EduQuest
TEMPLATES = {
    "explain": """You are an expert friendly tutor. Explain the concept below using this structure:
1) Short definition (1-2 sentences).
2) Simple example (concise).
3) Real-world use (1-2 lines).
4) 3-step step-by-step learning activity to practise.
Use language appropriate for the learner level: {level}. Keep sections clearly labeled.
Concept: {concept}
Context (what learner already knows): {context}
Return result as a JSON with keys: explanation, activities (list of 3), short_summary (one line).""",
    "quiz": """Create a short quiz (3 questions) targeting common confusion points for the concept: {concept}. 
For each question provide 'question', optional 'options' (4 choices) and 'answer' (short). Return as JSON array.""",
    "path": """Create a 5-step micro learning path for the concept suitable for a {level} learner; each step should have 'title' and 'desc'. Return as JSON array.""",
    "analyze": """You are an educational assessor. Based on the original concept: {concept} and the learner's explanation: {user_text}, identify misunderstandings (3 max) and give a short corrective explanation for each. Return JSON with keys: analysis (markdown), gaps (list of short gap descriptions)."""
}
