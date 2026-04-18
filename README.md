# Dividend Tracker

A Django web application for managing stock tickers, tracking dividends, and projecting monthly income.

## Requirements

- Python 3.10+
- Django 6.0+

## Setup

```bash
# Install dependencies
pip install django

# Apply database migrations
python manage.py migrate

# Create an admin superuser (optional)
python manage.py createsuperuser

# Start the development server
python manage.py runserver
```

The app will be available at **http://127.0.0.1:8000/**.

## Pages

| URL | Description |
|---|---|
| `/` | Dashboard — portfolio summary and income projections |
| `/tickers/` | List all tickers |
| `/tickers/add/` | Add a new ticker |
| `/tickers/<id>/` | Ticker detail with dividend history |
| `/tickers/<id>/edit/` | Edit a ticker |
| `/tickers/<id>/delete/` | Delete a ticker |
| `/dividends/` | List all recorded dividends |
| `/dividends/add/` | Record a new dividend |
| `/dividends/<id>/edit/` | Edit a dividend |
| `/dividends/<id>/delete/` | Delete a dividend |
| `/admin/` | Django admin interface |

## Usage

### 1. Add a Ticker

Go to `/tickers/add/` or click **Add Ticker** from the dashboard.

| Field | Description |
|---|---|
| Symbol | Stock ticker symbol (e.g. `AAPL`). Automatically uppercased. |
| Name | Company name (e.g. `Apple Inc.`) |
| Sector | Optional sector label (e.g. `Technology`) |
| Shares | Number of shares you hold |
| Cost Basis | Average price you paid per share |
| Current Price | Current market price per share |

### 2. Record a Dividend

Go to `/dividends/add/` or click **Record Dividend** from the dashboard.

| Field | Description |
|---|---|
| Ticker | Select from your existing tickers |
| Amount Per Share | Dividend amount per share (e.g. `0.2500`) |
| Ex-Date | Ex-dividend date |
| Pay Date | Payment date (optional) |
| Frequency | How often this dividend is paid: **Monthly**, **Quarterly**, **Semi-Annual**, or **Annual** |

The frequency is used to annualize the dividend for yield and income calculations.

### 3. Dashboard

The dashboard displays:

- **Portfolio Value** — total market value of all holdings
- **Total Gain/Loss** — unrealized gain or loss with percentage
- **Monthly Income** — projected monthly dividend income
- **Portfolio Yield** — weighted dividend yield across all holdings
- **Income Breakdown** — per-ticker monthly and annual income with individual yield
- **Income Projection** — weekly, monthly, quarterly, and annual income estimates

### 4. Yield Calculation

Dividend yield is calculated as:

```
Annual Dividend = (Latest Dividend Per Share) x (Frequency Multiplier)
Yield % = (Annual Dividend / Current Price) x 100
```

Frequency multipliers:

| Frequency | Multiplier |
|---|---|
| Monthly | 12 |
| Quarterly | 4 |
| Semi-Annual | 2 |
| Annual | 1 |

### 5. Admin Interface

Access the Django admin at `/admin/` to manage tickers and dividends with bulk editing. You must first create a superuser:

```bash
python manage.py createsuperuser
```

## Database

Uses SQLite by default. The database file is `db.sqlite3` in the project root. No additional database setup is required.

## Project Structure

```
StockProject/
├── config/                  # Django project configuration
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── dividends/               # Main application
│   ├── models.py            # Ticker and Dividend models
│   ├── views.py             # Dashboard and CRUD views
│   ├── forms.py             # Form definitions
│   ├── urls.py              # URL routing
│   ├── admin.py             # Admin registration
│   └── templates/dividends/ # HTML templates
├── db.sqlite3               # SQLite database
├── manage.py
└── README.md
```
