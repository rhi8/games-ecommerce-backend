from rest_framework import serializers

from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    platform_display = serializers.CharField(
        source="get_platform_display", read_only=True
    )

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "sku",
            "description",
            "genre",
            "platform",
            "platform_display",
            "price",
            "stock",
            "is_active",
            "created_at",
            "updated_at",
        ]
