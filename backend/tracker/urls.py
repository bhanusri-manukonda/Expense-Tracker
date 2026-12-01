from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from django.contrib.auth import views as av
from . import views as v
r = DefaultRouter()
for n, c in [("accounts", v.AccountV), ("categories", v.CategoryV), ("transactions", v.TransactionV), ("budgets", v.BudgetV), ("goals", v.GoalV)]:
    r.register(n, c, basename=n)
urlpatterns = [path("", include(r.urls)),
    path("auth/signup/", v.signup), path("auth/login/", obtain_auth_token), path("auth/logout/", v.logout),
    # Password reset: Django built-ins (emails print to console in dev). Wire a React page to these.
    path("dashboard/", v.dashboard), path("reports/", v.report), path("insights/", v.insights), path("ask/", v.ask),
    path("export/csv/", v.export_csv), path("export/pdf/", v.export_pdf), path("receipt/scan/", v.scan_receipt)]
