from django.urls import path
from . import views

app_name = "product"

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('live-search/', views.live_search, name='live_search'),
    path('<int:pk>/', views.product_detail, name='product_detail'),
    path('category/<slug:slug>/', views.product_by_category, name='product_by_category'),
    path("promo/", views.promo_products, name="promo_products"),

]