from django.db import models
from product.models import Product

# ====== Items du Panier ======
class OrderItem(models.Model):
    order = models.ForeignKey(
        "commande.Order",
        on_delete=models.CASCADE,
        related_name="panier_items"  # unique pour le panier
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="panier_order_items"  # unique pour le panier
    )
    quantity = models.PositiveIntegerField(default=1)

    def subtotal(self):
        return self.product.price * self.quantity