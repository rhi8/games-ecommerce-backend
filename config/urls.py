from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from catalog.views import ProductViewSet
from crm.views import ActivityViewSet, CustomerViewSet, LeadViewSet
from orders.views import OrderViewSet


def health(_request):
    return JsonResponse({"status": "ok", "service": "games-ecommerce-crm-backend"})


router = DefaultRouter()
router.register("products", ProductViewSet)
router.register("customers", CustomerViewSet)
router.register("leads", LeadViewSet)
router.register("activities", ActivityViewSet)
router.register("orders", OrderViewSet)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", health, name="health"),
    path("api/", include(router.urls)),
    path("api-auth/", include("rest_framework.urls")),
]
