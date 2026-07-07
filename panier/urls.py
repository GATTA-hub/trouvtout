from django.urls import path
from . import views

app_name = "panier"

urlpatterns = [
    path('', views.cart_detail, name='cart_detail'),

    # AJAX
    path('add/', views.add_to_cart_ajax, name='add_to_cart_ajax'),
    path('update/', views.cart_update_ajax, name='cart_update_ajax'),

    # Suppression
    path("remove/", views.remove_from_cart, name="remove_from_cart"),

    # Ajout classique (redirection)
    path('add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
]