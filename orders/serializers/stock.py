from rest_framework import serializers

from orders.models import Stocks


class CreateStockReqSerializer(serializers.ModelSerializer):

    class Meta:
        model = Stocks
        fields = ["name", "ticker"]

    def validate_name(self, value):
        name = " ".join(value.strip().split()).title()
        if Stocks.objects.filter(name__iexact=name).exists():
            raise serializers.ValidationError("A company with that name already exists.")
        return name

    def validate_ticker(self, value):
        ticker = value.strip().upper()
        if Stocks.objects.filter(ticker__iexact=ticker).exists():
            raise serializers.ValidationError("A company with that ticker already exists.")
        return ticker

    def create(self, validated_data):
        name = validated_data["name"]
        ticker = validated_data["ticker"]

        stock = Stocks.objects.create(name=name, ticker=ticker)

        return stock
