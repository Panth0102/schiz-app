# Schizophrenia Detection Web App

A Flask-based web application that uses a trained machine learning model to assist in early detection of schizophrenia symptoms. Built on the COBRE (Center for Biomedical Research Excellence) dataset, the app combines clinical screening, an empathetic chatbot, and a personal journalling tool into one interface.

---

## Features

- **ML-based Screening** — Takes age, years of schooling, gender, and four SAPS (Scale for the Assessment of Positive Symptoms) scores as input and predicts whether the profile aligns with schizophrenia or a sibling control.
- **Mood-aware Chatbot** — A supportive conversational interface where the user first sets their current mood, then engages in a text-based chat.
- **Journalling Tool** — Write and review personal journal entries during a session.
- **Session Report** — Download a plain-text summary of the prediction result, journal entries, and chat history.
- **Health Endpoint** — `/health` returns model load status for uptime monitoring.

---

## Screenshots

| Home | Prediction | Chatbot | Journal |
|------|-----------|---------|---------|
| ![Home](All%20Data/Screenshot/Home_Page.png) | ![Predict](All%20Data/Screenshot/Schizo.png) | ![Chat](All%20Data/Screenshot/Chatbot-Happy.png) | ![Journal](All%20Data/Screenshot/Journalling%20Tool.png) |

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.11, Flask 2.3 |
| ML | scikit-learn 1.3, NumPy, joblib |
| Frontend | HTML/CSS (Jinja2 templates) |
| Database | SQLite (session data) |
| Deployment | Render / Heroku / Railway |

---

## Project Structure

```
schiz-app/
├── app.py                  # Main Flask application
├── schiz_model.pkl         # Trained classification model
├── scaler.pkl              # Feature scaler (StandardScaler)
├── requirements.txt        # Python dependencies
├── runtime.txt             # Python version for deployment
├── Procfile                # Process file for Heroku/Render
├── templates/              # Jinja2 HTML templates
│   ├── layout.html
│   ├── index.html
│   ├── about.html
│   ├── predict.html
│   ├── chatbot.html
│   ├── journal.html
│   └── session_pdf.html
├── static/
│   ├── css/style.css
│   └── img/
└── All Data/               # Research documents, presentations, screenshots
```

---

## Getting Started

### Prerequisites

- Python 3.11+
- pip

### Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd schiz-app

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate         # Windows

# Install dependencies
pip install -r requirements.txt
```

### Running Locally

```bash
python app.py
```

The app will start at `http://localhost:5000`.

---

## ML Model

The model was trained on the COBRE dataset. It takes seven features:

| Feature | Description |
|---------|-------------|
| `age` | Patient age |
| `yrschool` | Years of schooling |
| `gender` | 0 = Female, 1 = Male |
| `q1` (SAPS 7) | Auditory hallucinations score |
| `q2` (SAPS 20) | Delusions of reference score |
| `q3` (SAPS 25) | Thought broadcasting score |
| `q4` (SAPS 34) | Bizarre behavior score |

SAPS scores measure the severity of positive symptoms of schizophrenia — higher scores indicate more severe symptoms.

**Output:** `Schizophrenia` or `Sibling (no schizophrenia)`

> ⚠️ This tool is for research and educational purposes only. It is not a clinical diagnostic instrument and should never replace professional psychiatric evaluation.

---

## Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for step-by-step instructions for Render, Heroku, Railway, and DigitalOcean.

**Environment variables for production:**

| Variable | Description |
|----------|-------------|
| `SECRET_KEY` | Flask session secret key |
| `FLASK_ENV` | Set to `production` in prod |
| `PORT` | Port to listen on (default: 5000) |

---

## License

This project was built for academic and research purposes.
