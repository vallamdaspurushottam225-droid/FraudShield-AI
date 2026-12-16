
from django.db import models


class Transaction(models.Model):

    transaction_id = models.AutoField(primary_key=True)

    sender_account = models.CharField(max_length=100)

    receiver_account = models.CharField(max_length=100)

    amount = models.FloatField()

    transaction_type = models.CharField(max_length=50)

    location = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    is_fraud = models.BooleanField(default=False)

    risk_score = models.FloatField(default=0.0)

    # Store complete AI decision trace
    decision_reason = models.TextField(blank=True)

    def __str__(self):
        return f"Transaction {self.transaction_id}"
