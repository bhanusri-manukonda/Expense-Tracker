# FinSight – Personal Expense Tracker (Financial Intelligence Platform)
Stack: Django REST + SQLite/MySQL + pandas/NumPy/scikit-learn + React (Vite) + Tesseract/OpenCV + optional Claude API.

## Run
Backend:  cd backend && pip install -r requirements.txt && python manage.py makemigrations tracker && python manage.py migrate && python manage.py runserver
Frontend: cd frontend && npm install && npm run dev   (opens on :5173, proxies /api to :8000)
Optional: set ANTHROPIC_API_KEY for AI narration; install Tesseract binary for receipt OCR.

## Design rules
- Every viewset filters by request.user; serializers reject foreign accounts/categories (data isolation).
- Totals are computed in pandas; the LLM only receives those facts and writes the explanation.
- Transfers are a separate kind and are excluded from income/expense reports.
- Forecasts are simple baselines (moving average, linear trend) with a caveat; anomalies are alerts, not fraud claims.

## Next steps
Password-reset React page (Django built-in views), Isolation Forest model, category-forecast, subscription detection, tests.
