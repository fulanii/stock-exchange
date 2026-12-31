from drf_spectacular.utils import extend_schema
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from orders.serializers import PlaceOderReqSerializer


@extend_schema(tags=["Orders"])
class PlaceOrder(APIView):
    serializer_class = PlaceOderReqSerializer
    permission_classes = [IsAuthenticated]

    def post(self, request):
        """
        A user places an order, such as "buy 10 shares at $50 or less".
        """
        return Response("Hello, world!")
