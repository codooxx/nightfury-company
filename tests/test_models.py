from django.test import TestCase
from core.models import Client, Invoice

class InvoiceTests(TestCase):
    def test_invoice_total(self):
        client = Client.objects.create(name="Test", phone="000")
        invoice = Invoice.objects.create(number="INV-1", client=client, subtotal=100, discount=10, tax=5)
        self.assertEqual(invoice.total, 95)
        self.assertEqual(invoice.balance, 95)

