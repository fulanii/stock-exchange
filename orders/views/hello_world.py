from rest_framework.views import APIView
from rest_framework.response import Response

class HelloWorld(APIView):
    serializer_class = None
    def get(self, request):
        """
        Just a simple hello world :)
        """
        return Response("Hello, world!")