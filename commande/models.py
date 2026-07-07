from django.db import models
from django.contrib.auth.models import User
from product.models import Product

# ====== Commande ======
class Order(models.Model):
    STATUS_CHOICES = (
        ("Non payé", "Non payé"),
        ("Payé", "Payé"),
        
    )

    PAYMENT_CHOICES = [
        ("Payer à la livraison", "Payer à la livraison"),
        # ("paiement_immediat", "Payer maintenant"),
    ]

    PAYMENT_METHODS = [
        ("orange money", "Orange Money"),
        ("wave", "Wave"),
        ("mtn", "MTN"),
        ("moov", "Moov"),
        ("visa", "Visa / Mastercard"),
    ]

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    full_name = models.CharField(max_length=200)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20)
    autre_numero = models.CharField(max_length=20, blank=True, null=True)
    district = models.CharField(max_length=200)          # Quartier
    city = models.CharField(max_length=100)             # Ville / Commune
    point_precis = models.CharField(max_length=200, blank=True, null=True)  # Point précis
    payment_type = models.CharField(max_length=20, choices=PAYMENT_CHOICES, default="Payer à la livraison")
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS, blank=True, null=True)
    total_price = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Non payé")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Commande #{self.id}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="order_items")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="order_items")
    quantity = models.PositiveIntegerField(default=1)

    def subtotal(self):
        return self.product.price * self.quantity  # méthode à appeler avec ()

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"


# ====== Sondages ======
class SurveyResponse(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    q1 = models.CharField(max_length=50, blank=True)
    q2 = models.CharField(max_length=50, blank=True)
    q3 = models.CharField(max_length=50, blank=True)
    q4 = models.CharField(max_length=10, blank=True)
    q5 = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Sondage - {self.submitted_at.strftime('%Y-%m-%d %H:%M')}"


# ====== Configuration des textes du sondage (modifiable par admin) ======
class SondageConfig(models.Model):
    question1 = models.CharField(max_length=255, blank=True, null=True, default="")
    question2 = models.CharField(max_length=255, blank=True, null=True, default="")
    question3 = models.CharField(max_length=255, blank=True, null=True, default="")
    question4 = models.CharField(max_length=255, blank=True, null=True, default="")
    satisfaction_label = models.CharField(max_length=255, blank=True, null=True, default="")
    contact_label = models.CharField(max_length=255, blank=True, null=True, default="")
    contact_placeholder = models.CharField(max_length=255, blank=True, null=True, default="")
    suggestion_label = models.CharField(max_length=255, blank=True, null=True, default="")
    suggestion_placeholder = models.CharField(max_length=255, blank=True, null=True, default="")
    bouton_envoyer = models.CharField(max_length=100, blank=True, null=True, default="")

    def __str__(self):
        return "Configuration du questionnaire"


# ====== Enregistrement des réponses clients ======
class ReponseSondage(models.Model):
    reponse1 = models.CharField(max_length=50)
    reponse2 = models.CharField(max_length=50)
    reponse3 = models.CharField(max_length=50)
    reponse4 = models.CharField(max_length=50)
    contact = models.CharField(max_length=255, blank=True, null=True)
    suggestion = models.TextField(blank=True, null=True)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Réponse du {self.date}"