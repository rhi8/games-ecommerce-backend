from rest_framework import viewsets

from .models import Product
from .serializers import ProductSerializer


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filterset_fields = ["platform", "genre", "is_active"]
    search_fields = ["name", "sku", "description"]
    ordering_fields = ["name", "price", "created_at"]
