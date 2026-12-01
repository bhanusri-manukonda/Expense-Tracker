from rest_framework import serializers
from .models import *

class OwnedMixin:
    """Data isolation: any related object must belong to the requesting user."""
    owned = []
    def validate(self, data):
        u = self.context["request"].user
        for f in self.owned:
            obj = data.get(f)
            if obj is not None and obj.user_id != u.id:
                raise serializers.ValidationError({f: "Not found."})
        return data

class AccountS(serializers.ModelSerializer):
    balance = serializers.SerializerMethodField()
    class Meta: model = Account; fields = ["id","name","type","opening_balance","balance"]
    def get_balance(self, a):
        from .analytics import account_balance
        return account_balance(a)
class CategoryS(serializers.ModelSerializer):
    class Meta: model = Category; fields = ["id","name"]
class TransactionS(OwnedMixin, serializers.ModelSerializer):
    owned = ["account","to_account","category"]
    class Meta: model = Transaction; fields = ["id","kind","amount","date","account","to_account","category","merchant","note"]
    def validate(self, data):
        data = super().validate(data)
        if data.get("kind") == "transfer" and not data.get("to_account"):
            raise serializers.ValidationError({"to_account": "Required for transfers."})
        if data.get("amount") is not None and data["amount"] <= 0:
            raise serializers.ValidationError({"amount": "Must be positive."})
        return data
class BudgetS(OwnedMixin, serializers.ModelSerializer):
    owned = ["category"]
    class Meta: model = Budget; fields = ["id","category","month","limit"]
class GoalS(serializers.ModelSerializer):
    progress = serializers.SerializerMethodField(); monthly_needed = serializers.SerializerMethodField()
    class Meta: model = Goal; fields = ["id","name","target","saved","deadline","progress","monthly_needed"]
    def get_progress(self, g): return round(float(g.saved) / float(g.target) * 100, 1) if g.target else 0
    def get_monthly_needed(self, g):
        from datetime import date
        months = max((g.deadline.year - date.today().year) * 12 + g.deadline.month - date.today().month, 1)
        return round(max(float(g.target - g.saved), 0) / months, 2)
