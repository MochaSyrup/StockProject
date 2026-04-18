from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    # Tickers
    path("tickers/", views.ticker_list, name="ticker_list"),
    path("tickers/add/", views.ticker_create, name="ticker_create"),
    path("tickers/<int:pk>/", views.ticker_detail, name="ticker_detail"),
    path("tickers/<int:pk>/edit/", views.ticker_edit, name="ticker_edit"),
    path("tickers/<int:pk>/delete/", views.ticker_delete, name="ticker_delete"),
    # Dividends
    path("dividends/", views.dividend_list, name="dividend_list"),
    path("dividends/add/", views.dividend_create, name="dividend_create"),
    path("dividends/<int:pk>/edit/", views.dividend_edit, name="dividend_edit"),
    path("dividends/<int:pk>/delete/", views.dividend_delete, name="dividend_delete"),
]
