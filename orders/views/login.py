from drf_spectacular.utils import extend_schema
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.parsers import JSONParser
from rest_framework.permissions import AllowAny


@extend_schema(tags=["Auth"])
class LoginView(ObtainAuthToken):
    """
    Log in with a username and password and get back an auth token.
    """

    parser_classes = [JSONParser]
    permission_classes = [AllowAny]
