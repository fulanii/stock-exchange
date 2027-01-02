from django.shortcuts import get_object_or_404
from drf_spectacular.utils import extend_schema
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from orders.models import Wallet
from orders.serializers import WalletSerializer


@extend_schema(tags=["Stocks"])
class WalletView(generics.RetrieveAPIView):
    """
    Show user wallet data
    """

    serializer_class = WalletSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return get_object_or_404(Wallet, user=self.request.user)
