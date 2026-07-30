from django.db import models


class Product(models.Model):
    """A game available for sale in the store."""

    class Platform(models.TextChoices):
        PC = "PC", "PC"
        PLAYSTATION = "PS", "PlayStation"
        XBOX = "XB", "Xbox"
        SWITCH = "SW", "Nintendo Switch"
        MOBILE = "MO", "Mobile"

    name = models.CharField(max_length=200)
    sku = models.CharField(max_length=64, unique=True)
    description = models.TextField(blank=True)
    genre = models.CharField(max_length=100, blank=True)
    platform = models.CharField(
        max_length=2, choices=Platform.choices, default=Platform.PC
    )
    price = models.DecimalField(max_digits=8, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self) -> str:
        return f"{self.name} ({self.get_platform_display()})"
