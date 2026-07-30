from decimal import Decimal

from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.models import Product
from crm.models import Activity, Customer, Lead
from orders.models import Order, OrderItem


class Command(BaseCommand):
    help = "Populate the database with demo CRM / catalog data."

    @transaction.atomic
    def handle(self, *args, **options):
        products = [
            {
                "name": "Stellar Odyssey",
                "sku": "GAME-001",
                "genre": "RPG",
                "platform": Product.Platform.PC,
                "price": Decimal("59.99"),
                "stock": 120,
            },
            {
                "name": "Neon Circuit",
                "sku": "GAME-002",
                "genre": "Racing",
                "platform": Product.Platform.PLAYSTATION,
                "price": Decimal("49.99"),
                "stock": 80,
            },
            {
                "name": "Dungeon Depths",
                "sku": "GAME-003",
                "genre": "Roguelike",
                "platform": Product.Platform.SWITCH,
                "price": Decimal("24.99"),
                "stock": 200,
            },
        ]
        for data in products:
            Product.objects.get_or_create(sku=data["sku"], defaults=data)

        customer, _ = Customer.objects.get_or_create(
            email="ada@example.com",
            defaults={
                "first_name": "Ada",
                "last_name": "Lovelace",
                "company": "Analytical Engines",
                "phone": "+1-555-0100",
            },
        )

        game = Product.objects.get(sku="GAME-001")
        lead, _ = Lead.objects.get_or_create(
            title="Interested in Stellar Odyssey bundle",
            customer=customer,
            defaults={
                "product": game,
                "status": Lead.Status.QUALIFIED,
                "source": Lead.Source.WEBSITE,
                "estimated_value": Decimal("119.98"),
            },
        )

        Activity.objects.get_or_create(
            customer=customer,
            lead=lead,
            subject="Intro call",
            defaults={"kind": Activity.Kind.CALL, "body": "Discussed bundle pricing."},
        )

        order, created = Order.objects.get_or_create(
            customer=customer, status=Order.Status.PAID
        )
        if created:
            OrderItem.objects.create(
                order=order, product=game, quantity=2, unit_price=game.price
            )

        self.stdout.write(self.style.SUCCESS("Demo data seeded."))
