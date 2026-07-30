from django.contrib import admin

from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "sku", "platform", "price", "stock", "is_active")
    list_filter = ("platform", "is_active", "genre")
    search_fields = ("name", "sku")
