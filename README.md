📖 Overview

FinSight is a full-stack personal finance application that goes beyond a basic expense tracker. It records income and expenses, manages budgets and goals, and uses data analysis and AI to answer questions like:

💸 Where is my money going?
📈 Am I spending more than last month?
🎯 Am I on track with my savings goals?
🔮 What will next month's expenses look like?

Design principle: all financial totals are computed deterministically with Pandas. The AI only explains those verified numbers, so it never invents figures.

✨ Features
Core
Feature	Description
🔐 Authentication	Signup, login, logout with token-based auth
🧾 Expense & Income Management	Add, edit, delete and view transactions
🗂️ Categories	Food, Travel, Shopping, Education, Bills (customizable)
📅 Transaction History	Date-wise records
🔍 Search & Filters	Filter by date, amount, category, merchant or note
🎯 Budgets	Monthly overall and per-category budgets with over-budget alerts
📊 Dashboard	Income, expenses, balance and category breakdown chart
📑 Reports	Monthly, quarterly and yearly summaries
📤 Export	Download CSV and PDF
🛡️ Data Isolation	Each user can only access their own records
Intelligence
Feature	Description
🤖 AI Insights	Natural-language monthly summaries and a Q&A assistant
🔮 Expense Forecasting	Moving-average and linear-trend baselines
🚨 Anomaly Detection	Unusual amounts, duplicate entries and category spikes
📷 Receipt Scanning (OCR)	Extracts amount, date and merchant, then suggests a category
🏆 Goal Tracking	Target, deadline, progress % and monthly saving needed
🏦 Multi-Account Support	Cash, bank, savings, credit card and wallet balances
🔁 Transfers	Moving money between accounts is not counted as an expense
🧠 Example: AI Insight

User asks: "Why did I spend more this month compared to last month?"

FinSight responds:

Your spending increased by 18% compared to October. Food expenses increased by ₹1,500 and shopping expenses increased by ₹2,000.

The percentages and amounts come from Pandas. The LLM only writes the explanation.

🛠️ Tech Stack
Layer	Technologies
Frontend	React 18, Vite, Recharts, HTML5, CSS3, JavaScript (ES6+)
Backend	Python, Django, Django REST Framework
Database	SQLite (default), MySQL-ready
Data & ML	Pandas, NumPy, Scikit-learn
AI	Anthropic Claude API (optional)
OCR	Tesseract, OpenCV
Reports	ReportLab (PDF), Python csv
🏗️ Architecture
┌──────────────┐    REST/JSON     ┌────────────────────────┐
│  React (UI)  │ ───────────────▶ │  Django REST Framework │
│  Dashboard   │ ◀─────────────── │  Token Auth + Per-user │
└──────────────┘                  │  Query Filtering       │
                                  └───────────┬────────────┘
                                              │
              ┌───────────────────────────────┼───────────────────┐
              ▼                               ▼                   ▼
      ┌──────────────┐              ┌──────────────────┐   ┌────────────┐
      │  Database    │              │ Analytics Engine │   │ OCR Engine │
      │ SQLite/MySQL │              │ Pandas · NumPy   │   │ Tesseract  │
      └──────────────┘              │ Forecast · Alerts│   │ + OpenCV   │
                                    └────────┬─────────┘   └────────────┘
                                             │ verified facts only
                                             ▼
                                    ┌──────────────────┐
                                    │  LLM (optional)  │
                                    │ Narrates results │
                                    └──────────────────┘
📁 Project Structure
expense-tracker/
├── backend/
│   ├── manage.py
│   ├── requirements.txt
│   ├── config/              # Django settings and root URLs
│   └── tracker/
│       ├── models.py        # Account, Category, Transaction, Budget, Goal
│       ├── serializers.py   # Validation and ownership checks
│       ├── views.py         # API endpoints
│       ├── analytics.py     # Pandas analytics, forecast, anomalies, AI
│       └── urls.py
├── frontend/
│   ├── index.html
│   ├── package.json
│   └── src/
│       ├── App.jsx          # Login, dashboard, transactions
│       ├── main.jsx
│       └── style.css
├── database/
│   └── schema.sql           # Reference MySQL schema
└── README.md
🚀 Getting Started
Prerequisites
Python 3.10+
Node.js 18+
Git
1. Clone the repository
bash
git clone https://github.com/bhanusri-manukonda/expense-tracker.git
cd expense-tracker
2. Run the backend
bash
cd backend
pip install django djangorestframework django-cors-headers pandas numpy
python manage.py makemigrations tracker
python manage.py migrate
python manage.py runserver

API runs at http://127.0.0.1:8000/api/

3. Run the frontend
bash
cd frontend
npm install
npm run dev

Open http://localhost:5173, click New here?, sign up, and start tracking.

4. Optional features
Feature	Install
PDF export	pip install reportlab
AI summaries & Q&A	pip install anthropic and set ANTHROPIC_API_KEY
Receipt OCR	pip install pytesseract opencv-python-headless pillow and install the Tesseract program
ML experiments	pip install scikit-learn
🔌 API Reference

All endpoints (except signup and login) require the header Authorization: Token <your-token>.

Method	Endpoint	Description
POST	/api/auth/signup/	Create account
POST	/api/auth/login/	Get auth token
POST	/api/auth/logout/	Invalidate token
GET/POST	/api/transactions/	List (with filters) or create
PUT/DELETE	/api/transactions/{id}/	Update or delete
GET/POST	/api/accounts/	Accounts and balances
GET/POST	/api/categories/	Categories
GET/POST	/api/budgets/	Monthly budgets
GET/POST	/api/goals/	Savings goals
GET	/api/dashboard/	Summary, budgets, forecast, alerts
GET	/api/reports/?period=monthly	monthly, quarterly or yearly
GET	/api/insights/	AI monthly summary
POST	/api/ask/	Ask a question about your finances
GET	/api/export/csv/	Download CSV
GET	/api/export/pdf/	Download PDF
POST	/api/receipt/scan/	Upload a receipt image (OCR)

Transaction filters: ?category=1&kind=expense&from=2026-11-01&to=2026-11-30&min=100&max=5000&q=swiggy

🔒 Security & Design Decisions
Data isolation: every query is filtered by the logged-in user, and serializers reject accounts or categories belonging to other users.
Deterministic money maths: totals are calculated in Pandas, never by an LLM.
Transfers are not expenses: they are a separate transaction type, so reports stay accurate.
Honest forecasting: predictions are simple baselines shown with a caveat, not claimed as accurate on small datasets.
Anomalies are alerts, not accusations: an unusual transaction is not necessarily fraud, so users review and confirm.
Secrets stay out of Git: API keys live in environment variables.
🗺️ Roadmap
[x] Authentication and per-user data isolation
[x] Transactions, categories, budgets, goals, accounts
[x] Dashboard, reports, CSV/PDF export
[x] AI insights, forecasting, anomaly alerts, OCR endpoint
[ ] Password-reset page
[ ] Frontend screens for budgets, goals, accounts and receipt upload
[ ] Isolation Forest anomaly model
[ ] Category-wise forecasting
[ ] Subscription detection
[ ] Unit and API tests
[ ] Docker setup and deployment
📸 Screenshots

Add screenshots here after running the app:

![Dashboard](docs/dashboard.png)

👩‍💻 Author

Bhanusri Manukonda Final-year B.Tech CSE student · Aspiring Software Developer

GitHub LinkedIn

<div align="center">

⭐ If you like this project, give it a star on GitHub!

</div>
