from django.contrib import admin

from .models import Activity, Customer, Lead


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "company", "created_at")
    search_fields = ("first_name", "last_name", "email", "company")


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ("title", "customer", "status", "source", "estimated_value")
    list_filter = ("status", "source")
    search_fields = ("title",)


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ("kind", "subject", "customer", "lead", "created_at")
    list_filter = ("kind",)
    search_fields = ("subject", "body")
