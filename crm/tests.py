from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from catalog.models import Product
from crm.models import Customer, Lead


class ApiSmokeTests(TestCase):
    def test_health_endpoint(self):
        response = self.client.get("/api/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")

    def test_create_customer_and_lead(self):
        customer = Customer.objects.create(
            first_name="Grace",
            last_name="Hopper",
            email="grace@example.com",
        )
        product = Product.objects.create(
            name="Compiler Quest", sku="GAME-TEST", price=Decimal("9.99")
        )

        create = self.client.post(
            "/api/leads/",
            data={
                "title": "Wants Compiler Quest",
                "customer": customer.id,
                "product": product.id,
                "estimated_value": "9.99",
            },
            content_type="application/json",
        )
        self.assertEqual(create.status_code, 201, create.content)

        listing = self.client.get("/api/leads/")
        self.assertEqual(listing.status_code, 200)
        self.assertEqual(listing.json()["count"], 1)
        self.assertEqual(Lead.objects.count(), 1)
