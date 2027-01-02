from django.shortcuts import get_object_or_404
from drf_spectacular.utils import extend_schema
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from orders.models import Portfolio
from orders.serializers import PortfolioSerializer


@extend_schema(tags=["Stocks"])
class PortfolioView(generics.ListAPIView):
    """
    Show user portfolio data, list all stock user owns (pending too)
    """

    serializer_class = PortfolioSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Portfolio.objects.filter(user=self.request.user)
