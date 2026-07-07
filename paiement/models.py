from django.db import models


class Paiement(models.Model):
    METHOD_CHOICES = (
        ("orange", "Orange Money"),
        ("mtn", "MTN MoMo"),
        ("wave", "Wave"),
        ("cod", "Paiement à la livraison"),
    )

    order = models.OneToOneField("commande.Order", on_delete=models.CASCADE)
    method = models.CharField(max_length=20, choices=METHOD_CHOICES)
    amount = models.PositiveIntegerField()
    status = models.CharField(max_length=20, default="en_attente")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Paiement {self.order.id}"