from django.db import models


class Stocks(models.Model):
    name = models.CharField(unique=True)
    ticker = models.CharField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.ticker}"
