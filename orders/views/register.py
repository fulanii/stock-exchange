from django.contrib.auth.models import User
from rest_framework import generics
from rest_framework.permissions import AllowAny
from orders.serializers import ResgisterUserReqSerializer


class RegisterUserView(generics.CreateAPIView):
    """
    """
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = ResgisterUserReqSerializer
