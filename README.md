# Stock Analysis Platform

A simple stock analysis tool for Indian markets. Ask questions in English or Hindi about stocks and get instant analysis.

## 🚀 Quick Start

### 1. Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: .\venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### 2. Frontend Setup (new terminal)
```bash
cd frontend-new
npm install
npm start
```

### 3. Open in Browser
- Frontend: http://localhost:3000
- API Docs: http://localhost:8000/docs

## 💡 How It Works
1. Type your question about any Indian stock
2. Get instant analysis and insights
3. Works in both English and Hindi

Example questions:
- "Is TCS a good buy?"
- "Reliance ka future kya hai?"
- "Explain P/E ratio in simple terms"

## ⚙️ Tech Stack
- Frontend: React
- Backend: FastAPI (Python)
- AI: Claude API

---
Made with ❤️ for learning purposes

```
┌──────────────────────────────────────────────────────────────┐
│                      Frontend (React)                         │
│              Chat Interface + Dashboard                       │
└──────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌──────────────────────────────────────────────────────────────┐
│                    Backend (FastAPI)                          │
│                                                               │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │   Ticker    │  │    Data     │  │    Technical        │  │
│  │  Resolver   │  │   Fetcher   │  │    Analysis         │  │
│  │ (Local DB)  │  │ (yfinance)  │  │  (RSI, MACD...)     │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
│                                                               │
│  ┌───────────────────────────────────────────────────────┐  │
│  │                    Claude AI                           │  │
│  │  • Understanding natural language                      │  │
│  │  • Web search for verification                         │  │
│  │  • Intelligent analysis synthesis                      │  │
│  │  • Response generation (Hindi/English)                 │  │
│  └───────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌──────────────────────────────────────────────────────────────┐
│                    External Services                          │
│                                                               │
│  • yfinance (Stock data - FREE)                              │
│  • Claude API (AI + Web Search - PAID)                       │
│  • NSE/BSE/SEBI (via web search)                             │
└──────────────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Anthropic API Key (get from https://console.anthropic.com)

### Installation

1. **Clone and navigate to the project:**
```bash
cd financial-intel-platform
```

2. **Set up Python environment:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3. **Set your API key:**
```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

4. **Run the backend:**
```bash
uvicorn main:app --reload --port 8000
```

5. **Open API docs:**
Navigate to `http://localhost:8000/docs`

---

## 📡 API Endpoints

### Main Chat
```
POST /api/chat
{
    "message": "TCS kaisa stock hai?"
}
```

### Verify Rumor
```
POST /api/verify
{
    "rumor": "Infosys is giving 1:1 bonus",
    "ticker": "INFY"  // optional
}
```

### Analyze Stock
```
POST /api/analyze
{
    "ticker": "RELIANCE",
    "timeframe": "1y"
}
```

### Predict Impact
```
POST /api/predict-impact
{
    "ticker": "RELIANCE",
    "event": "acquires a tech company"
}
```

### Get Investment Advice
```
POST /api/advice
{
    "capital": 200000,
    "risk_level": "medium",
    "experience_years": 1,
    "investment_horizon_years": 5
}
```

### Explain Term
```
POST /api/explain
{
    "term": "P/E ratio",
    "language": "hinglish"
}
```

### Quick Stock Data
```
GET /api/stock/TCS
GET /api/resolve/Reliance
```

---

## 💰 Cost Breakdown

| Component | Cost |
|-----------|------|
| Stock Data (yfinance) | FREE |
| Technical Analysis | FREE (local Python) |
| Ticker Resolution | FREE (local database) |
| Claude AI calls | ~$0.003-0.01 per query |
| Web Search | ~$0.01 per search |

**Typical query cost: ₹0.50 - ₹2.00**

---

## 📁 Project Structure

```
financial-intel-platform/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── config.py               # Configuration
│   ├── requirements.txt        # Dependencies
│   │
│   ├── data/
│   │   ├── __init__.py
│   │   └── indian_companies.py # Company database
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── requests.py         # Request models
│   │   └── responses.py        # Response models
│   │
│   └── services/
│       ├── __init__.py
│       ├── data_fetcher.py     # yfinance wrapper
│       ├── technical_analysis.py
│       ├── ticker_resolver.py  # Company name → ticker
│       └── claude_ai.py        # Claude API integration
│
├── frontend/                   # React app (to be built)
│   └── src/
│
└── README.md
```

---

## 🔧 Configuration

Edit `backend/config.py` for:
- API keys
- Market hours
- Trusted news sources
- Technical analysis parameters
- Investment thresholds

---

## 🧪 Testing

```bash
# Test stock data
curl http://localhost:8000/api/stock/TCS

# Test ticker resolution
curl http://localhost:8000/api/resolve/Reliance

# Test chat
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "TCS kaisa hai?"}'
```

---

## 🛡️ Disclaimer

This application is for **educational and informational purposes only**. 
- Not SEBI registered
- Not financial advice
- Always do your own research
- Past performance ≠ future results
- Stock market investments are subject to market risks

---

## 📝 License

MIT License - feel free to use and modify.

---

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Make changes
4. Submit pull request

---

## 📧 Support

For issues or questions, open a GitHub issue.

---

**Made with ❤️ for Indian retail investors**
