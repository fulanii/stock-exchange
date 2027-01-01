from django.conf import settings
from django.db import models


class Orders(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        COMPLETED = "COMPLETED", "Completed"
        FAILED = "FAILED", "Failed"
        IN_PROGRESS = "IN PROGRESS", "In Progress"

    class Side(models.TextChoices):
        BUY = "BUY", "Buy"
        SELL = "SELL", "Sell"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="orders",
    )

    ticker = models.ForeignKey("Stocks", on_delete=models.CASCADE, related_name="orders")
    quantity = models.PositiveIntegerField()
    price_cents = models.PositiveIntegerField()

    side = models.CharField(choices=Side.choices)
    status = models.CharField(choices=Status.choices, default=Status.PENDING)
    remaining = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
