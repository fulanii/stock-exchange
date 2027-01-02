from django.urls import path

from .views import LoginView, OrderView, PortfolioView, RegisterUserView, StocksView, WalletView

urlpatterns = [
    path("order/", OrderView.as_view(), name="place-oder"),
    path("register/", RegisterUserView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    path("stock/", StocksView.as_view(), name="stock"),
    path("wallet/", WalletView.as_view(), name="wallet"),
    path("portfolio/", PortfolioView.as_view(), name="portfolio"),
]
