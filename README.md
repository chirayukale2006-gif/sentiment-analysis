# 🤖 AI Sentiment Analyzer

A full stack AI-powered product sentiment analysis web application that uses LLaMA AI to simulate and analyze product sentiment based on its training knowledge.

---

## 🚀 Features

- 🔍 Analyze sentiment for any popular product
- ✅ Positive, Negative, Neutral review breakdown
- 🏆 Overall POSITIVE / NEGATIVE verdict
- 📊 Search history with last 5 analyses
- 💾 PostgreSQL database storage
- 🔄 Auto-refreshing history every 5 seconds

---

## ⚠️ How It Works 

This app uses **Groq's LLaMA 70B AI model** which generates sentiment analysis based on its training knowledge about popular products.

- ✅ Works well for **popular products** (iPhone, Samsung, OnePlus etc.)
- ⚠️ May not be accurate for **new or unknown products**
- 🔜 **Next version** will scrape real reviews from Amazon/Flipkart

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | HTML, CSS, JavaScript |
| **Backend** | Python, Flask, Flask-CORS |
| **AI Model** | LLaMA 3.3 70B via Groq API |
| **Database** | PostgreSQL |
| **Security** | python-dotenv |

---

## 📂 Project Structure

```
sentiment-analysis/
│
├── sentiment.py        ← Flask backend + AI logic
├── index.html          ← Frontend UI
├── requirements.txt    ← Python dependencies
├── .env                ← API keys (never commit!)
├── .gitignore          ← Ignores .env
└── README.md           ← This file
```

---

## ⚙️ Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/chirayukale2006-gif/sentiment-analysis.git
cd sentiment-analysis
```

### 2️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Setup PostgreSQL
```bash
psql -U postgres
CREATE DATABASE sentimentdb;
\c sentimentdb
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    verdict VARCHAR(50),
    positive INTEGER,
    negative INTEGER,
    neutral INTEGER
);
```

### 4️⃣ Setup environment variables
Create a `.env` file:
```
GROQ_KEY=your_groq_api_key_here
```

Get your free Groq API key at [console.groq.com](https://console.groq.com)

### 5️⃣ Run the backend
```bash
python sentiment.py
```

### 6️⃣ Open the frontend
Open `index.html` in your browser

---

## 🔑 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/analyze` | Analyze product sentiment |
| GET | `/history` | Get last 5 searches |

### POST `/analyze`
**Request:**
```json
{
    "product": "iPhone 13"
}
```

**Response:**
```json
{
    "product": "iPhone 13",
    "verdict": "POSITIVE",
    "positive": 14,
    "negative": 3,
    "neutral": 3
}
```

---

## 📸 Architecture

```
User enters product name
         ↓
Flask REST API receives request
         ↓
Groq AI (LLaMA 3.3 70B) analyzes sentiment
based on training knowledge
         ↓
Counts positive/negative/neutral
         ↓
Saves result to PostgreSQL
         ↓
Returns verdict to frontend
         ↓
History auto-refreshes every 5 seconds
```

---

## 🔮 Upcoming Features (v2)

- 🕷️ Real review scraping from Amazon/Flipkart
- 📈 Price history tracking
- 🔔 Price drop Telegram alerts
- 🔐 User authentication
- 📊 Visual charts with Matplotlib

---

## 🔒 Security

- API keys stored in `.env` file
- `.gitignore` prevents `.env` from being committed
- SQL injection prevented using parameterized queries

---

## 📚 What I Learned Building This

- ✅ Flask REST API development
- ✅ AI API integration (Groq/LLaMA)
- ✅ PostgreSQL database operations
- ✅ Frontend to Backend communication via fetch()
- ✅ CORS handling
- ✅ Environment variable security
- ✅ Full stack project architecture

---

## 👨‍💻 Author

**Chirayu Kale** — Built while learning Python backend and AI integration from scratch 

