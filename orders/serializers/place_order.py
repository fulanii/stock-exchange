from rest_framework import serializers


class PlaceOderReqSerializer(serializers.Serializer):
    shares_ticker = serializers.IntegerField(min_value=1)
    quantity = serializers.IntegerField(min_value=1)
    min_amount_cents = serializers.IntegerField(min_value=1)
