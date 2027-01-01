from django.urls import path

from .views import LoginView, OrderView, RegisterUserView, StocksView

urlpatterns = [
    path("order/", OrderView.as_view(), name="place-oder"),
    path("register/", RegisterUserView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    path("stock/", StocksView.as_view(), name="stock"),
]
