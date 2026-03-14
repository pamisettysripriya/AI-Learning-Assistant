## 📚 AI Learning Assistant

An **AI-powered learning assistant** that explains concepts, generates quizzes, tracks learning progress, and creates personalized study plans using **Large Language Models (LLMs)**.

This project demonstrates how **Generative AI can be used to build an interactive educational platform**.

---

# 🚀 Features

### 🧠 AI Concept Explanation

* Enter any topic and receive a **clear AI-generated explanation**.
* Designed to make concepts easy to understand.

### ❓ Interactive Quiz Generation

* Generates **multiple-choice questions** automatically.
* Quiz behaves like a **real test system**:

  * One question at a time
  * Select an option
  * Immediate feedback

### 📊 Learning Progress Tracking

* Quiz results are stored in a **SQLite database**.
* Displays **scores for each topic**.

### 🗺 Personalized Study Plans

* AI generates a **structured roadmap** for learning a topic.

### 📖 Saved Topics

* Previously searched topics appear in the sidebar.
* Users can quickly **reopen earlier topics**.

---

# 📸 Screenshots

## Home Page
![Home Page](home_page.png)

## AI Generated Explanation
![explanation](explanation.png)

## Study Plan Generation
![Study Plan](study_plan.png)

## Interactive Quiz Question
![Quiz Question](quiz_question.png)

## Final Quiz Score
![Final Score](final_score.png)

## Final Page
![Final Page](final_page.png)

---

# 🧠 How It Works

1. Enter a topic.
2. The AI generates a **concept explanation**.
3. Generate a **study plan**.
4. Start an **AI-generated quiz**.
5. Quiz results are stored and shown in the **progress dashboard**.

---

# 🛠 Tech Stack

### Frontend

* Streamlit

### Backend

* Python

### Generative AI

* OpenRouter API
* Model used: `stepfun/step-3.5-flash:free`

### Database

* SQLite

### Libraries

* streamlit
* requests
* pandas

---

# 📂 Project Structure

```
ai-learning-assistant
│
├── app.py
├── config.py
├── requirements.txt
├── learning.db
│
├── models
│   └── ai_model.py
│
├── modules
│   ├── explain_topic.py
│   ├── quiz_generator.py
│   └── study_plan.py
│
├── utils
│   ├── database.py
│   └── prompts.py
│
│
└── README.md
```

---

# ⚙️ Installation

Clone the repository:

```
git clone https://github.com/yourusername/ai-learning-assistant.git
```

Go to the project directory:

```
cd ai-learning-assistant
```

Create a virtual environment:

```
python -m venv .venv
```

Activate the environment:

Windows:

```
.venv\Scripts\activate
```

Install dependencies:

```
pip install -r requirements.txt
```

---

# 🔑 API Setup

Create an API key at:

```
https://openrouter.ai
```

Add it to **config.py**:

```python
OPENROUTER_API_KEY = "your_api_key_here"
```

---

# ▶ Running the Application

Start the Streamlit app:

```
streamlit run app.py
```

---

# 🎯 Learning Objectives

This project demonstrates:

* Building applications with **Generative AI**
* Integrating **LLM APIs with Python**
* Designing **interactive quiz systems**
* Implementing **learning progress tracking**
* Creating UI dashboards using **Streamlit**

---

# 🔮 Future Improvements

* Upload **PDF notes → AI explains & generates quizzes**
* Add **user authentication**
* Advanced **learning analytics dashboard**
* Multiple **AI model support**

---

# 📜 License

This project is open-source under the **MIT License**.
