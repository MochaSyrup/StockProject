from decimal import Decimal
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Ticker, Dividend
from .forms import TickerForm, DividendForm


def dashboard(request):
    tickers = Ticker.objects.prefetch_related("dividends").all()

    total_value = sum(t.total_value for t in tickers)
    total_cost = sum(t.total_cost for t in tickers)
    total_gain = total_value - total_cost
    total_gain_pct = (total_gain / total_cost * 100) if total_cost else Decimal("0")
    annual_income = sum(t.annual_dividend_income for t in tickers)
    monthly_income = annual_income / 12 if annual_income else Decimal("0")
    portfolio_yield = (annual_income / total_value * 100) if total_value else Decimal("0")

    # Monthly income breakdown by ticker
    monthly_breakdown = []
    for t in tickers:
        ann = t.annual_dividend_income
        if ann > 0:
            monthly_breakdown.append({
                "ticker": t,
                "monthly": ann / 12,
                "annual": ann,
                "yield_pct": t.dividend_yield,
            })

    weekly_income = annual_income / 52 if annual_income else Decimal("0")
    quarterly_income = annual_income / 4 if annual_income else Decimal("0")

    context = {
        "tickers": tickers,
        "total_value": total_value,
        "total_cost": total_cost,
        "total_gain": total_gain,
        "total_gain_pct": total_gain_pct,
        "annual_income": annual_income,
        "monthly_income": monthly_income,
        "weekly_income": weekly_income,
        "quarterly_income": quarterly_income,
        "portfolio_yield": portfolio_yield,
        "monthly_breakdown": monthly_breakdown,
    }
    return render(request, "dividends/dashboard.html", context)


def ticker_list(request):
    tickers = Ticker.objects.prefetch_related("dividends").all()
    return render(request, "dividends/ticker_list.html", {"tickers": tickers})


def ticker_create(request):
    if request.method == "POST":
        form = TickerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Ticker added successfully.")
            return redirect("ticker_list")
    else:
        form = TickerForm()
    return render(request, "dividends/ticker_form.html", {"form": form, "title": "Add Ticker"})


def ticker_edit(request, pk):
    ticker = get_object_or_404(Ticker, pk=pk)
    if request.method == "POST":
        form = TickerForm(request.POST, instance=ticker)
        if form.is_valid():
            form.save()
            messages.success(request, "Ticker updated successfully.")
            return redirect("ticker_list")
    else:
        form = TickerForm(instance=ticker)
    return render(request, "dividends/ticker_form.html", {"form": form, "title": "Edit Ticker"})


def ticker_delete(request, pk):
    ticker = get_object_or_404(Ticker, pk=pk)
    if request.method == "POST":
        ticker.delete()
        messages.success(request, f"{ticker.symbol} deleted.")
        return redirect("ticker_list")
    return render(request, "dividends/ticker_confirm_delete.html", {"ticker": ticker})


def ticker_detail(request, pk):
    ticker = get_object_or_404(Ticker, pk=pk)
    dividends = ticker.dividends.all()
    return render(request, "dividends/ticker_detail.html", {
        "ticker": ticker,
        "dividends": dividends,
    })


def dividend_list(request):
    dividends = Dividend.objects.select_related("ticker").all()
    return render(request, "dividends/dividend_list.html", {"dividends": dividends})


def dividend_create(request):
    if request.method == "POST":
        form = DividendForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Dividend recorded.")
            return redirect("dividend_list")
    else:
        form = DividendForm()
    return render(request, "dividends/dividend_form.html", {"form": form, "title": "Record Dividend"})


def dividend_edit(request, pk):
    dividend = get_object_or_404(Dividend, pk=pk)
    if request.method == "POST":
        form = DividendForm(request.POST, instance=dividend)
        if form.is_valid():
            form.save()
            messages.success(request, "Dividend updated.")
            return redirect("dividend_list")
    else:
        form = DividendForm(instance=dividend)
    return render(request, "dividends/dividend_form.html", {"form": form, "title": "Edit Dividend"})


def dividend_delete(request, pk):
    dividend = get_object_or_404(Dividend, pk=pk)
    if request.method == "POST":
        dividend.delete()
        messages.success(request, "Dividend deleted.")
        return redirect("dividend_list")
    return render(request, "dividends/dividend_confirm_delete.html", {"dividend": dividend})
