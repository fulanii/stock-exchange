from drf_spectacular.utils import extend_schema
from rest_framework import generics
from rest_framework.permissions import IsAdminUser, IsAuthenticated

from orders.models import Stocks
from orders.serializers import CreateStockReqSerializer


@extend_schema(tags=["Stocks"])
class StocksView(generics.ListCreateAPIView):
    """
    List all stocks, or add a new one with a name and ticker.
    """

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAdminUser()]
        return [IsAuthenticated()]

    queryset = Stocks.objects.all()
    serializer_class = CreateStockReqSerializer
