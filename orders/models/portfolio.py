from django.conf import settings
from django.db import models


class Portfolio(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="portfolio")
    stock = models.ForeignKey("Stocks", on_delete=models.PROTECT, related_name="portfolio")
    quantity = models.PositiveIntegerField(default=0)
    held_quantity = models.PositiveIntegerField(default=0)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "stock"], name="unique_user_stock"),
            models.CheckConstraint(
                condition=models.Q(held_quantity__lte=models.F("quantity")),
                name="held_quantity_lte_quantity",
            ),
        ]
