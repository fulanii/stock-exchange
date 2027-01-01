from rest_framework import serializers

from orders.models import Orders, Stocks


class OrderSerializer(serializers.ModelSerializer):
    ticker = serializers.CharField()
    quantity = serializers.IntegerField(min_value=1)
    price_cents = serializers.IntegerField(min_value=1)

    class Meta:
        model = Orders
        fields = "__all__"
        read_only_fields = ["id", "user", "status", "remaining", "created_at", "updated_at"]

    def validate_ticker(self, value):
        ticker = value.strip().upper()
        try:
            stock = Stocks.objects.get(ticker=ticker)
            return stock
        except Stocks.DoesNotExist:
            raise serializers.ValidationError(f"A company with ticker '{ticker}' doesn't exists.")

    def create(self, validated_data):
        ticker = validated_data["ticker"]
        quantity = validated_data["quantity"]
        price_cents = validated_data["price_cents"]

        order = Orders.objects.create(
            user=self.context["request"].user,
            ticker=ticker,
            side=validated_data["side"],
            quantity=quantity,
            price_cents=price_cents,
            remaining=quantity,
        )
        return order
