from django.urls import path

from .views import LoginView, PlaceOrder, RegisterUserView

urlpatterns = [
    path("place-order/", PlaceOrder.as_view(), name="place-oder"),
    path("register/", RegisterUserView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
]
