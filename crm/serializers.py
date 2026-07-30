from rest_framework import serializers

from .models import Activity, Customer, Lead


class CustomerSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(read_only=True)

    class Meta:
        model = Customer
        fields = [
            "id",
            "first_name",
            "last_name",
            "full_name",
            "email",
            "phone",
            "company",
            "notes",
            "created_at",
            "updated_at",
        ]


class LeadSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(
        source="get_status_display", read_only=True
    )
    customer_name = serializers.CharField(source="customer.full_name", read_only=True)

    class Meta:
        model = Lead
        fields = [
            "id",
            "title",
            "customer",
            "customer_name",
            "product",
            "status",
            "status_display",
            "source",
            "estimated_value",
            "assigned_to",
            "created_at",
            "updated_at",
        ]


class ActivitySerializer(serializers.ModelSerializer):
    kind_display = serializers.CharField(source="get_kind_display", read_only=True)

    class Meta:
        model = Activity
        fields = [
            "id",
            "customer",
            "lead",
            "kind",
            "kind_display",
            "subject",
            "body",
            "created_at",
        ]
