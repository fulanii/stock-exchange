from django.contrib.auth.models import User
from drf_spectacular.utils import extend_schema
from rest_framework import generics
from rest_framework.permissions import AllowAny

from orders.serializers import ResgisterUserReqSerializer


@extend_schema(tags=["Auth"])
class RegisterUserView(generics.CreateAPIView):
    """
    Create a new user account with a username and password.
    """

    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = ResgisterUserReqSerializer
