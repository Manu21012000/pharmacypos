from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group

from inventory.models import Supplier, Product, Batch
from sales.models import Sale, SaleItem


class Command(BaseCommand):
    help = "Bootstrap demo data: user roles, sample users, inventory, and a sample sale."

    def handle(self, *args, **options):
        User = get_user_model()

        # Create groups / roles
        for name in ["Admin", "Manager", "Cashier"]:
            Group.objects.get_or_create(name=name)

        # Create demo users
        if not User.objects.filter(username="manager").exists():
            manager = User.objects.create_user("manager", password="manager123")
            manager.groups.add(Group.objects.get(name="Manager"))
            self.stdout.write(self.style.SUCCESS("Created demo manager user"))

        if not User.objects.filter(username="cashier").exists():
            cashier = User.objects.create_user("cashier", password="cashier123")
            cashier.groups.add(Group.objects.get(name="Cashier"))
            self.stdout.write(self.style.SUCCESS("Created demo cashier user"))

        # Suppliers
        supplier, _ = Supplier.objects.get_or_create(
            name="HealthCare Suppliers",
            defaults={"phone": "0700000000"},
        )

        # Products
        paracetamol, _ = Product.objects.get_or_create(
            sku="PARA-500",
            defaults={
                "name": "Paracetamol 500mg",
                "unit_price": 10,
                "reorder_level": 20,
            },
        )
        amoxicillin, _ = Product.objects.get_or_create(
            sku="AMOX-250",
            defaults={
                "name": "Amoxicillin 250mg",
                "unit_price": 25,
                "reorder_level": 15,
            },
        )

        # Batches
        from datetime import date, timedelta

        Batch.objects.get_or_create(
            product=paracetamol,
            batch_number="P500-A",
            defaults={
                "expiry_date": date.today() + timedelta(days=180),
                "quantity": 200,
                "supplier": supplier,
            },
        )
        Batch.objects.get_or_create(
            product=amoxicillin,
            batch_number="AMX-1",
            defaults={
                "expiry_date": date.today() + timedelta(days=90),
                "quantity": 100,
                "supplier": supplier,
            },
        )

        # Simple sample sale if none exist
        if not Sale.objects.exists():
            sale = Sale.objects.create(total_amount=0)
            batch = Batch.objects.filter(product=paracetamol).first()
            if batch:
                qty = 3
                unit_price = paracetamol.unit_price
                line_total = qty * unit_price
                SaleItem.objects.create(
                    sale=sale,
                    product=paracetamol,
                    batch=batch,
                    quantity=qty,
                    unit_price=unit_price,
                    line_total=line_total,
                )
                sale.total_amount = line_total
                sale.save()
                self.stdout.write(self.style.SUCCESS("Created sample sale for Paracetamol"))

        self.stdout.write(self.style.SUCCESS("Demo bootstrap complete."))


