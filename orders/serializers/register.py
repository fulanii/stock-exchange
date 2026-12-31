from django.contrib.auth.models import User
from rest_framework import serializers


class ResgisterUserReqSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ["username", "password"]

    def create(self, validated_data):
        data = validated_data

        user = User.objects.create_user(
            username=data["username"], password=data["password"]
        )

        return user

    def validate_username(self, value):
        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError("A user with that username already exists.")
        return value