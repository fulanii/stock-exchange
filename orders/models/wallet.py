from django.conf import settings
from django.db import models


class Wallet(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="account")
    cash_cents = models.PositiveBigIntegerField(default=0)
    held_cents = models.PositiveBigIntegerField(default=0)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(held_cents__lte=models.F("cash_cents")),
                name="held_cents_lte_cash_cents",
            ),
        ]
