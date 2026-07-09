# 🎓 LearnMate AI

**Personalized Learning, Powered by AI**

LearnMate AI is an AI-powered personalized learning application that helps users understand concepts, practice interactive quizzes, receive personalized feedback, and track their learning progress.

## 🚀 Live Demo

**[Launch LearnMate AI](https://ailearningbuddy-jydrhyjjepywnxwwmvszr8.streamlit.app/)**

## ✨ Features

- Difficulty-based concept explanations
- Real-life examples for better understanding
- AI-generated interactive quizzes
- Automated quiz scoring and answer review
- Topic-based question answering
- Personalized answer evaluation and feedback
- Learning progress dashboard
- Quiz history storage using SQLite
- Light and Dark mode compatible UI

## 🛠️ Tech Stack

- Python
- Streamlit
- Gemini API
- SQLite
- HTML & CSS
- Git & GitHub

## ⚙️ Run Locally

Clone the repository:

```bash
git clone https://github.com/Patilgayatri02/Ai_Learning_Buddy.git
cd Ai_Learning_Buddy
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create:

```text
.streamlit/secrets.toml
```

Add your Gemini API key:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Run the application:

```bash
streamlit run app.py
```

## 📁 Project Structure

```text
Ai_Learning_Buddy/
├── app.py
├── database/
│   └── database_service.py
├── prompts/
│   └── prompt_templates.py
├── services/
│   └── gemini_service.py
├── styles/
│   └── style.css
├── requirements.txt
├── .gitignore
└── README.md
```

## 🔐 Security

The Gemini API key is stored using Streamlit Secrets and excluded from GitHub using `.gitignore`.

## 🔮 Future Improvements

- User authentication
- Persistent cloud database
- Personalized learning recommendations
- Adaptive quiz difficulty
- Learning analytics and progress charts

## 👩‍💻 Developer

**Gayatri Patil**

BE Electronics & Telecommunication graduate interested in Software Development and AI-powered applications.
