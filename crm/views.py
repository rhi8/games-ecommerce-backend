from rest_framework import viewsets

from .models import Activity, Customer, Lead
from .serializers import ActivitySerializer, CustomerSerializer, LeadSerializer


class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    search_fields = ["first_name", "last_name", "email", "company"]
    ordering_fields = ["last_name", "created_at"]


class LeadViewSet(viewsets.ModelViewSet):
    queryset = Lead.objects.select_related("customer", "product").all()
    serializer_class = LeadSerializer
    filterset_fields = ["status", "source", "customer"]
    search_fields = ["title"]
    ordering_fields = ["created_at", "estimated_value"]


class ActivityViewSet(viewsets.ModelViewSet):
    queryset = Activity.objects.select_related("customer", "lead").all()
    serializer_class = ActivitySerializer
    filterset_fields = ["kind", "customer", "lead"]
    search_fields = ["subject", "body"]
    ordering_fields = ["created_at"]
