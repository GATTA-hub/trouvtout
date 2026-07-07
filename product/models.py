from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products"
    )

    name = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    # Prix normal (avant promotion)
    old_price = models.PositiveIntegerField(
        verbose_name="Prix normal"
    )

    # Prix final (calculé automatiquement)
    price = models.PositiveIntegerField(
        editable=False,
        verbose_name="Prix de vente"
    )

    # Pourcentage de réduction
    discount_percent = models.PositiveSmallIntegerField(
        default=0,
        verbose_name="Réduction (%)"
    )

    # Produit en promotion ?
    is_promo = models.BooleanField(
        default=False,
        verbose_name="En promotion"
    )

    # Date de fin de la promotion
    promo_end = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="Fin de la promotion"
    )

    # Stock
    stock = models.PositiveIntegerField(default=0)

    image = models.ImageField(
        upload_to="products/",
        blank=True,
        null=True
    )

    available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):

        # Vérifie que la réduction reste entre 0 et 100
        if self.discount_percent < 0:
            self.discount_percent = 0

        if self.discount_percent > 100:
            self.discount_percent = 100

        # Calcul automatique du prix
        if self.is_promo and self.discount_percent > 0:
            self.price = int(
                self.old_price * (100 - self.discount_percent) / 100
            )
        else:
            self.price = self.old_price

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name