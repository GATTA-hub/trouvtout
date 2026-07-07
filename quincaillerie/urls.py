from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView
from product import views as product_views

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # Applications
    path('panier/', include('panier.urls', namespace='panier')),  # ⚡ Mettre avant product
    path('commande/', include('commande.urls')),  # commandes
    # path('paiement/', include('paiement.urls', namespace='paiement')),

    # ⚡ Pages produits
    path('product/', include('product.urls', namespace='product')),

    # Pages statiques
    path('about/', TemplateView.as_view(template_name='commande/about.html'), name='about'),
    path('profile/', TemplateView.as_view(template_name='commande/profile.html'), name='profile'),

    # ⚡ Racine du site → liste des produits
    path('', product_views.product_list, name='home'),
    
]

# Servir les médias en dev
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)