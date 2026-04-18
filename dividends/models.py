from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class Ticker(models.Model):
    symbol = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=200)
    sector = models.CharField(max_length=100, blank=True)
    shares = models.DecimalField(
        max_digits=12, decimal_places=4, default=0,
        validators=[MinValueValidator(Decimal("0"))],
    )
    cost_basis = models.DecimalField(
        max_digits=12, decimal_places=2, default=0,
        help_text="Average cost per share",
        validators=[MinValueValidator(Decimal("0"))],
    )
    current_price = models.DecimalField(
        max_digits=12, decimal_places=2, default=0,
        validators=[MinValueValidator(Decimal("0"))],
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["symbol"]

    def __str__(self):
        return f"{self.symbol} - {self.name}"

    def save(self, *args, **kwargs):
        self.symbol = self.symbol.upper()
        super().save(*args, **kwargs)

    @property
    def total_value(self):
        return self.shares * self.current_price

    @property
    def total_cost(self):
        return self.shares * self.cost_basis

    @property
    def gain_loss(self):
        return self.total_value - self.total_cost

    @property
    def gain_loss_pct(self):
        if self.total_cost == 0:
            return Decimal("0")
        return (self.gain_loss / self.total_cost) * 100

    @property
    def annual_dividend_income(self):
        dividends = self.dividends.all()
        if not dividends.exists():
            return Decimal("0")
        latest = dividends.order_by("-ex_date").first()
        return latest.amount_per_share * latest.frequency_multiplier * self.shares

    @property
    def dividend_yield(self):
        if self.current_price == 0:
            return Decimal("0")
        dividends = self.dividends.all()
        if not dividends.exists():
            return Decimal("0")
        latest = dividends.order_by("-ex_date").first()
        annual_div = latest.amount_per_share * latest.frequency_multiplier
        return (annual_div / self.current_price) * 100


class Dividend(models.Model):
    FREQUENCY_CHOICES = [
        ("M", "Monthly"),
        ("Q", "Quarterly"),
        ("S", "Semi-Annual"),
        ("A", "Annual"),
    ]
    FREQUENCY_MULTIPLIERS = {"M": 12, "Q": 4, "S": 2, "A": 1}

    ticker = models.ForeignKey(
        Ticker, on_delete=models.CASCADE, related_name="dividends"
    )
    amount_per_share = models.DecimalField(
        max_digits=10, decimal_places=4,
        validators=[MinValueValidator(Decimal("0.0001"))],
    )
    ex_date = models.DateField()
    pay_date = models.DateField(blank=True, null=True)
    frequency = models.CharField(max_length=1, choices=FREQUENCY_CHOICES, default="Q")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-ex_date"]

    def __str__(self):
        return f"{self.ticker.symbol} - ${self.amount_per_share} on {self.ex_date}"

    @property
    def frequency_multiplier(self):
        return self.FREQUENCY_MULTIPLIERS.get(self.frequency, 4)

    @property
    def total_payment(self):
        return self.amount_per_share * self.ticker.shares
