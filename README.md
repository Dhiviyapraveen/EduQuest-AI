# EduQuest AI — Concept Clarity Tutor 🎓

**Tagline:** *"Ask anything, learn your way."* 🧠

A personalized AI tutor powered by Google Gemini that not only explains concepts but detects your learning gaps and creates a micro learning path tailored for you.

## 💡 Unique Features

### 🎯 Dynamic Concept Breakdown
- **Definition** → **Example** → **Real-world Application**
- Clear, structured explanations adapted to your learning level

### 📊 Level Selection
Choose how you want to learn:
- **Explain like I'm 10** - Simple, fun explanations
- **Explain like I'm 15** - Teen-friendly with more depth
- **College student** - Advanced, technical understanding

### 🧪 Smart Quiz Generator
- Automatically generates quizzes targeting common confusion areas
- Multiple-choice questions with detailed explanations
- Instant feedback to reinforce learning

### 🛣️ Micro Learning Path
- 5-step personalized learning journey
- Progresses from basics to practical application
- Structured roadmap to master any concept

### 📝 Learning Report & Gap Analysis
- AI provides a summary of what you understood
- Identifies specific knowledge gaps
- Offers corrective explanations for misunderstandings

## 🛠 Tech Stack

- **Frontend**: Streamlit
- **Backend**: Python
- **AI Model**: Google Gemini API (gemini-1.5-flash, gemini-1.5-pro)
- **Data**: On-demand concept explanations

## 🚀 Setup & Run

### Prerequisites
- Python 3.8 or higher
- Google Gemini API key ([Get one here](https://makersuite.google.com/app/apikey))

### Installation

1. **Clone the repository:**
```bash
git clone <repository-url>
cd EduQuest-AI
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Set up your Gemini API key:**

   **Option A:** Set environment variable
   ```bash
   export GEMINI_API_KEY="your-api-key-here"
   ```

   **Option B:** Enter the key directly in the app sidebar when prompted

4. **Run the application:**
```bash
streamlit run streamlit_app.py
```

5. **Open your browser** to `http://localhost:8501`

## 📖 How to Use

1. **Enter a Concept**: Type any topic you want to learn (e.g., "Quantum Entanglement", "Machine Learning", "Photosynthesis")
2. **Select Your Level**: Choose your preferred explanation complexity
3. **Add Context** (Optional): Share what you already know to get more targeted explanations
4. **Choose Options**: 
   - ✅ Generate quiz for practice
   - ✅ Create learning path
5. **Click "Teach me!"** and let the AI work its magic
6. **Test Your Understanding**: Write what you learned in your own words
7. **Get Gap Analysis**: Receive personalized feedback on areas to review

## 🚀 Future Expansion Ideas

- **🎤 Speech-to-Text Integration**: Students can speak their doubts and get conversational responses
- **🌐 Multi-language Support**: Learn in your preferred language
- **📚 Concept Library**: Save and organize your learning journey
- **👥 Collaborative Learning**: Share learning paths with peers
- **📊 Progress Tracking**: Visual dashboard of learning progress
- **🎨 Visual Aids**: Auto-generate diagrams and illustrations

## 📁 Project Structure

```
EduQuest-AI/
├── streamlit_app.py      # Main Streamlit application
├── utils.py              # Gemini API wrapper and tutoring logic
├── prompts.py            # Optimized prompt templates for Gemini
├── requirements.txt      # Python dependencies
├── README.md             # Documentation
└── sample_data/          # Sample data files
    └── concepts.json     # Example concepts (optional)
```

## 🔑 API Keys & Costs

This project uses the **Google Gemini API**:
- Free tier available with generous limits
- Costs may apply for high-volume usage
- Check [Google AI pricing](https://ai.google.dev/pricing) for details

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📄 License

This project is open-source and available under the MIT License.

## 🙏 Acknowledgments

- Powered by Google Gemini AI
- Built with Streamlit
- Inspired by the mission to make learning accessible and personalized for everyone

---

**Happy Learning!** 🎓✨
