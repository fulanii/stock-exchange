from drf_spectacular.utils import extend_schema
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from orders.models import Orders
from orders.serializers import OrderSerializer


@extend_schema(tags=["Orders"])
class OrderView(generics.ListCreateAPIView):
    """
    List your own orders, newest first, or place a new one.
    """

    def get_queryset(self):
        return Orders.objects.filter(user=self.request.user).order_by("-created_at")

    queryset = Orders.objects.all()
    permission_classes = [IsAuthenticated]
    serializer_class = OrderSerializer
