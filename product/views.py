# product/views.py

from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.core.paginator import Paginator
from .models import Product, Category


# =========================
# Liste des produits + recherche + pagination
# =========================
def product_list(request, category_slug=None):

    category = None
    categories = Category.objects.all()

    # Produits disponibles
    products = Product.objects.filter(available=True).order_by('id')

    # produit promo
    promo_products = Product.objects.filter(
        available=True,
        is_promo=True
        ).order_by("-id")[:10]
    


    # Recherche
    query = request.GET.get("q", "").strip()
    if query:
        products = products.filter(name__icontains=query)

    # Filtre catégorie
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category).order_by('id')

    # Pagination (sur les produits filtrés)
    paginator = Paginator(products, 15)
    page_number = request.GET.get('page')
    products_page = paginator.get_page(page_number)

    # Tous les produits (si utilisés ailleurs)
    all_products = Product.objects.filter(available=True).order_by('id')

    # =========================
    # Produits des bannières
    # 1 bannière = 1 catégorie
    # Ordre = ordre des catégories dans la base
    # =========================
    ordered_categories = Category.objects.order_by("id")

    banner_products = []

    for cat in ordered_categories:
        banner_products.append(
            Product.objects.filter(
                category=cat,
                available=True
            ).order_by("id")
        )

    return render(request, 'product/product_list.html', {
        'products': products_page,
        'all_products': all_products,
        'banner_products': banner_products,
        'categories': categories,
        'selected_category': category,
        'promo_products': promo_products
    })


# =========================
# Détails d’un produit
# =========================
def product_detail(request, pk):

    product = get_object_or_404(Product, pk=pk)

    # Produits similaires (même catégorie)
    related_products = Product.objects.filter(
        category=product.category,
        available=True
    ).exclude(pk=product.pk)[:8]

    return render(request, "product/product_detail.html", {
        "product": product,
        "related_products": related_products
    })


# =========================
# Recherche AJAX / live search
# =========================
def live_search(request):

    query = request.GET.get("q", "").strip()
    results = []

    if query:
        products = Product.objects.filter(
            name__icontains=query,
            available=True
        )[:10]

        for p in products:
            results.append({
                "id": p.id,
                "name": p.name,
                "price": p.price,
                "image_url": p.image.url if p.image else "",
            })

    return JsonResponse(results, safe=False)


# =========================
# Produits par catégorie
# =========================
def product_by_category(request, slug):

    category = get_object_or_404(Category, slug=slug)
    categories = Category.objects.all()

    products = Product.objects.filter(
        category=category,
        available=True
    )

    # Pagination
    paginator = Paginator(products, 15)
    page_number = request.GET.get('page')
    products_page = paginator.get_page(page_number)

    return render(request, "product/product_list.html", {
        "categories": categories,
        "selected_category": category,
        "products": products_page,
        "all_products": Product.objects.filter(available=True)
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)

    # Produits similaires
    related_products_list = Product.objects.filter(
        category=product.category,
        available=True
    ).exclude(pk=product.pk)

    # Pagination
    paginator = Paginator(related_products_list, 8)
    page_number = request.GET.get('page')
    related_products = paginator.get_page(page_number)

    return render(request, 'product/product_detail.html', {
        'product': product,
        'related_products': related_products
    })

def promo_products(request):

    products = Product.objects.filter(
        is_promo=True,
        available=True
    ).order_by("-created_at")

    paginator = Paginator(products, 20)
    page = request.GET.get("page")

    products = paginator.get_page(page)

    categories = Category.objects.all()

    context = {
        "products": products,
        "categories": categories,
    }

    return render(
        request,
        "product/promo_products.html",
        context
    )