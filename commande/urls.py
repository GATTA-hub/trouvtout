from django.urls import path
from . import views

app_name = "commande"

urlpatterns = [
    # Pages statiques
    path('profile/', views.profile, name='profile'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('livraison-retour/', views.livraison_retour, name='livraison_retour'),
    path('moyens-paiement/', views.moyens_paiement, name='moyens_paiement'),
    path('product-confidence/', views.product_confidence, name='product_confidence'),

    # Checkout
    path('checkout/', views.checkout, name='checkout'),
    path('checkout/success/', views.checkout_success, name='checkout_success'),

    # Sondage
    path('sondage/', views.sondage, name='sondage'),
    path('merci/', views.merci_sondage, name='merci_sondage'),

    # Commandes
    path('orders-by-email/', views.orders_by_email, name='orders_by_email'),
    path('orders/', views.orders_by_email, name='orders'),

    # PDF facture
    path('invoice/<int:order_id>/', views.generate_invoice_pdf, name='generate_invoice_pdf'),
]