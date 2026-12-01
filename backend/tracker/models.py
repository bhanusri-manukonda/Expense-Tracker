from django.conf import settings
from django.db import models
U = settings.AUTH_USER_MODEL

class Account(models.Model):
    TYPES = [("cash","Cash"),("bank","Bank"),("savings","Savings"),("credit","Credit card"),("wallet","Wallet")]
    user = models.ForeignKey(U, on_delete=models.CASCADE)
    name = models.CharField(max_length=60)
    type = models.CharField(max_length=10, choices=TYPES, default="cash")
    opening_balance = models.DecimalField(max_digits=12, decimal_places=2, default=0)

class Category(models.Model):
    user = models.ForeignKey(U, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    class Meta: unique_together = ("user", "name")

class Transaction(models.Model):
    KINDS = [("income","Income"),("expense","Expense"),("transfer","Transfer")]
    user = models.ForeignKey(U, on_delete=models.CASCADE)
    kind = models.CharField(max_length=10, choices=KINDS)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    date = models.DateField()
    account = models.ForeignKey(Account, on_delete=models.CASCADE, related_name="txns")
    to_account = models.ForeignKey(Account, null=True, blank=True, on_delete=models.CASCADE, related_name="incoming")
    category = models.ForeignKey(Category, null=True, blank=True, on_delete=models.SET_NULL)
    merchant = models.CharField(max_length=100, blank=True)
    note = models.CharField(max_length=200, blank=True)
    class Meta: ordering = ["-date", "-id"]

class Budget(models.Model):
    user = models.ForeignKey(U, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, null=True, blank=True, on_delete=models.CASCADE)  # null = overall
    month = models.CharField(max_length=7)  # "2026-11"
    limit = models.DecimalField(max_digits=12, decimal_places=2)

class Goal(models.Model):
    user = models.ForeignKey(U, on_delete=models.CASCADE)
    name = models.CharField(max_length=80)
    target = models.DecimalField(max_digits=12, decimal_places=2)
    saved = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    deadline = models.DateField()
