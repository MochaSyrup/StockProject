from django.contrib import admin
from .models import Ticker, Dividend


class DividendInline(admin.TabularInline):
    model = Dividend
    extra = 1


@admin.register(Ticker)
class TickerAdmin(admin.ModelAdmin):
    list_display = ["symbol", "name", "sector", "shares", "current_price"]
    search_fields = ["symbol", "name"]
    list_filter = ["sector"]
    inlines = [DividendInline]


@admin.register(Dividend)
class DividendAdmin(admin.ModelAdmin):
    list_display = ["ticker", "amount_per_share", "ex_date", "pay_date", "frequency"]
    list_filter = ["frequency", "ticker"]
    date_hierarchy = "ex_date"
