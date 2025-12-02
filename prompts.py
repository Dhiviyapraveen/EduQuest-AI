# Prompt templates for EduQuest AI - Optimized for Google Gemini
TEMPLATES = {
    "explain": """You are an expert friendly tutor. Explain the concept below using this structure:

**Concept:** {concept}
**Learner Level:** {level}
**What learner already knows:** {context}

Please provide a comprehensive explanation using these sections:

1) **Definition**: Provide a clear, concise definition (1-2 sentences)
2) **Simple Example**: Give a practical, easy-to-understand example
3) **Real-World Application**: Explain where and how this concept is used in real life (1-2 lines)
4) **Learning Activities**: List 3 step-by-step activities to practice and reinforce understanding

Use language appropriate for a {level} learner. Keep sections clearly labeled and easy to follow.

Return your response as a valid JSON object with these exact keys:
{{
  "explanation": "Complete markdown-formatted explanation including all 4 sections above",
  "activities": ["activity 1", "activity 2", "activity 3"],
  "short_summary": "One-line summary of the key takeaway"
}}

Ensure the JSON is properly formatted and parseable.""",

    "quiz": """Create a short quiz with 3 multiple-choice questions for the concept: **{concept}**

Target common confusion points and assess understanding at different levels.

For each question, provide:
- A clear question statement
- 4 answer options (labeled A, B, C, D)
- The correct answer with a brief explanation

Return your response as a valid JSON array with this structure:
[
  {{
    "question": "Question text here?",
    "options": ["A) Option 1", "B) Option 2", "C) Option 3", "D) Option 4"],
    "answer": "Correct option with brief explanation"
  }}
]

Ensure the JSON is properly formatted and parseable.""",

    "path": """Create a 5-step micro learning path for mastering the concept: **{concept}**

The path should be appropriate for a **{level}** learner and progress from foundational understanding to practical application.

Each step should include:
- A clear, actionable title
- A brief description of what to learn/practice in that step

Return your response as a valid JSON array with this structure:
[
  {{
    "title": "Step title",
    "desc": "What to learn and practice in this step"
  }}
]

Ensure the JSON is properly formatted and parseable.""",

    "analyze": """You are an educational assessor. Analyze the learner's understanding based on:

**Original Concept:** {concept}
**Learner's Explanation:** {user_text}

Provide:
1. An assessment of their understanding (what they got right, what's missing or incorrect)
2. Identify up to 3 specific knowledge gaps or misunderstandings
3. For each gap, provide a short corrective explanation

Return your response as a valid JSON object with this structure:
{{
  "analysis": "Detailed markdown-formatted assessment of understanding",
  "gaps": [
    "Gap 1: Brief description and correction",
    "Gap 2: Brief description and correction",
    "Gap 3: Brief description and correction"
  ]
}}

Ensure the JSON is properly formatted and parseable."""
}
