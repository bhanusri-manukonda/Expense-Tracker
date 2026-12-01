# FinSight – Smart Financial Intelligence System

\<p align="center">

**An intelligent personal finance management and analytics platform**

Track your money. Understand your spending. Make smarter financial decisions.

\</p>

---

## 📌 About the Project

**FinSight** is a smart financial management system designed to help users track income, monitor expenses, manage budgets, and understand their financial habits through data analytics and AI-powered insights.

The application combines full-stack web development, data analysis, statistical forecasting, and optional AI-generated financial summaries to provide a centralized platform for personal finance management.

Instead of simply recording transactions, FinSight helps users understand where their money goes, identify unusual spending patterns, and make informed financial decisions.

## 🎯 Project Objectives

- Simplify personal income and expense management.
- Provide clear insights into monthly financial activities.
- Monitor spending across different categories.
- Identify unusual transactions and spending patterns.
- Estimate future expenses using statistical techniques.
- Generate downloadable financial reports.
- Support better budgeting and saving decisions.

## ✨ Key Features

### 1. Personal Finance Management

- User registration and login.
- Secure token-based authentication.
- Income and expense tracking.
- Multiple financial accounts.
- Transaction categorization.
- Transaction history management.

### 2. Financial Dashboard

- Monthly income summary.
- Total expense calculation.
- Available balance overview.
- Category-wise expense visualization.
- Recent transaction records.

### 3. Smart Budget Management

- Create monthly budgets.
- Set category-wise spending limits.
- Monitor actual spending against budgets.
- Identify budget overruns.

### 4. Intelligent Financial Analytics

- Monthly income and expense analysis.
- Previous-month spending comparison.
- Category-wise spending analysis.
- Identification of unusual transactions.
- Detection of possible duplicate expenses.
- Spending trend analysis.

### 5. Predictive Expense Analysis

- Three-month moving average.
- Linear trend-based expense estimation.
- Monthly spending forecasts.
- Historical spending analysis.

*Forecasts are statistical estimates and depend on the availability and quality of historical data.*

### 6. AI-Powered Financial Insights

- Automatically generated financial summaries.
- Personalized spending observations.
- AI-assisted financial questions and answers.
- Saving suggestions based on calculated financial information.

**AI integration:** Anthropic API is optional. The application also provides a rule-based fallback when an API key is unavailable.

### 7. Reports and Data Export

- Export transaction records to CSV.
- Generate PDF transaction reports.
- Access financial records for further analysis.

### 8. Additional Backend Capabilities

- Financial goal management.
- Receipt scanning using OCR.
- Merchant and expense category suggestions.
- Account transfers.

*Some backend capabilities have API support but are not yet fully integrated into the current frontend.*

---

## 🛠️ Technology Stack

| Domain                       | Technologies                      |
| ---------------------------- | --------------------------------- |
| Frontend                     | React.js, HTML5, CSS3, JavaScript |
| Frontend Tool                | Vite                              |
| Backend                      | Python, Django                    |
| API Development              | Django REST Framework             |
| Database                     | SQLite                            |
| Data Analysis                | Pandas, NumPy                     |
| Machine Learning / Analytics | Scikit-learn                      |
| Data Visualization           | Recharts                          |
| AI Integration               | Anthropic API                     |
| OCR                          | Tesseract, Pytesseract, OpenCV    |
| PDF Generation               | ReportLab                         |
| Development Tools            | VS Code, Git, GitHub              |

## 🏗️ System Architecture

FinSight follows a full-stack architecture in which the React frontend communicates with the Django REST API.

```text
                 USER
                   |
                   v
          REACT FRONTEND
             (Vite)
                   |
                   v
            REST API
       (Django REST Framework)
                   |
          +--------+--------+
          |        |        |
          v        v        v
       Finance  Analytics   AI
       Manager  Engine    Insights
          |        |        |
          +--------+--------+
                   |
                   v
              DATABASE
               SQLite
                   |
                   v
          FINANCIAL INSIGHTS
          REPORTS & FORECASTS
```

## 📂 Project Structure

```text
Smart-Financial-Intelligence-System/
│
├── expense-tracker/
│   │
│   ├── frontend/
│   │   ├── src/
│   │   │   ├── App.jsx
│   │   │   ├── main.jsx
│   │   │   └── style.css
│   │   ├── index.html
│   │   ├── package.json
│   │   └── vite.config.js
│   │
│   ├── backend/
│   │   ├── config/
│   │   │   ├── settings.py
│   │   │   └── urls.py
│   │   │
│   │   ├── tracker/
│   │   │   ├── models.py
│   │   │   ├── views.py
│   │   │   ├── serializers.py
│   │   │   ├── analytics.py
│   │   │   └── urls.py
│   │   │
│   │   ├── manage.py
│   │   └── requirements.txt
│   │
│   ├── database/
│   │   └── schema.sql
│   │
│   └── README.md
```

## ⚙️ Installation and Setup

Follow these steps to run the project on your local machine.

### Prerequisites

Install the following before starting:

- Python 3.10 or later
- Node.js and npm
- Git
- Visual Studio Code

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project:

```bash
cd expense-tracker
```

### Step 2: Set Up the Backend

Navigate to the backend folder:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
pip install django djangorestframework django-cors-headers
```

Apply database migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

Start the Django development server:

```bash
python manage.py runserver
```

Backend server:

`http://127.0.0.1:8000/`

### Step 3: Set Up the Frontend

Open another terminal and navigate to the frontend directory:

```bash
cd expense-tracker/frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Frontend server:

`http://localhost:5173/`

### Step 4: Optional AI Configuration

To enable AI-generated financial insights, configure your Anthropic API key as an environment variable.

Windows PowerShell:

```powershell
$env:ANTHROPIC_API_KEY="YOUR_API_KEY"
```

Install the Anthropic Python package if necessary:

```bash
pip install anthropic
```

Restart the Django server after configuring the key.

### Step 5: Optional Receipt OCR Configuration

Receipt scanning requires the Tesseract OCR application to be installed separately, in addition to the Python OCR dependencies.

---

## 🔌 Backend API Endpoints

| Method   | Endpoint             | Purpose                     |
| -------- | -------------------- | --------------------------- |
| POST     | `/api/auth/signup/`  | Register a user             |
| POST     | `/api/auth/login/`   | Authenticate a user         |
| POST     | `/api/auth/logout/`  | Log out                     |
| GET/POST | `/api/accounts/`     | Manage accounts             |
| GET/POST | `/api/categories/`   | Manage categories           |
| GET/POST | `/api/transactions/` | Manage transactions         |
| GET/POST | `/api/budgets/`      | Manage budgets              |
| GET/POST | `/api/goals/`        | Manage financial goals      |
| GET      | `/api/dashboard/`    | Retrieve dashboard data     |
| GET      | `/api/reports/`      | Generate financial reports  |
| GET      | `/api/insights/`     | Retrieve financial insights |
| POST     | `/api/ask/`          | Ask financial questions     |
| GET      | `/api/export/csv/`   | Export CSV reports          |
| GET      | `/api/export/pdf/`   | Export PDF reports          |
| POST     | `/api/receipt/scan/` | Scan receipts using OCR     |

Authenticated endpoints use token-based authentication.

---

## 🧠 Intelligent Analytics Approach

The system uses data analysis and statistical techniques to understand financial activities.

| Technique            | Application                               |
| -------------------- | ----------------------------------------- |
| Pandas               | Transaction processing and grouping       |
| NumPy                | Numerical calculations and trend analysis |
| Moving Average       | Expense forecasting                       |
| Linear Regression    | Spending trend estimation                 |
| Statistical Analysis | Unusual expense identification            |
| OCR                  | Extracting information from receipts      |
| LLM Integration      | Natural-language financial summaries      |

**Important:** Financial calculations are performed by the analytics engine. The optional AI component explains the computed results rather than independently calculating or inventing financial figures.

---

## 🚀 Future Enhancements

The following improvements can extend FinSight into a more advanced financial intelligence platform:

- [ ] Interactive financial dashboard with advanced charts.
- [ ] Complete frontend integration for financial goals.
- [ ] Receipt scanning and automatic transaction creation.
- [ ] Advanced expense prediction using machine learning.
- [ ] Personalized savings recommendations.
- [ ] Recurring expense detection.
- [ ] Bank statement import and transaction categorization.
- [ ] Multi-currency support.
- [ ] Email and notification alerts.
- [ ] Mobile-responsive interface.
- [ ] Cloud database integration.
- [ ] Enhanced security and deployment configuration.

## 🔐 Security Considerations

- Token-based user authentication.
- User-specific financial data filtering.
- Validation of related financial records.
- Password hashing through Django authentication.
- Environment variables for external API credentials.

Before production deployment, configure secure secret management, restricted CORS settings, HTTPS, production database credentials, and appropriate Django security settings.

## 🎓 Project Information

**Project Name:** FinSight – Smart Financial Intelligence System

**Project Category:** Full Stack Web Development / Financial Technology

**Project Type:** Personal Finance Management and Intelligent Analytics

**Primary Programming Language:** Python and JavaScript

**Architecture:** Full Stack Client–Server Architecture

**Database:** SQLite

## 👩‍💻 Developer

**Bhanusri Manukonda**

Computer Science and Engineering Student | Aspiring Software Developer

**Technical Interests:**

- Python Programming
- Full Stack Web Development
- Data Analytics
- Artificial Intelligence
- Database Management Systems

**GitHub:** [Visit My GitHub Profile](https://github.com/bhanusri-manukonda)

---

## ⭐ Support

If you find this project interesting, consider giving it a ⭐ on GitHub.

Your feedback and suggestions are always welcome!

**FinSight – Turn Financial Data into Smarter Decisions.**
