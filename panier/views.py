from django.shortcuts import render, redirect
from django.http import JsonResponse
from product.models import Product
import json


# ------------------ UTILITAIRES ------------------

def get_cart(request):
    cart = request.session.get("cart", {})

    if not isinstance(cart, dict):
        cart = {}

    cleaned = {}

    for k, v in cart.items():
        try:
            qty = int(v)
            if qty > 0:
                cleaned[str(k)] = qty
        except:
            continue

    if cleaned:
        request.session["cart"] = cleaned
    else:
        request.session.pop("cart", None)

    return cleaned


def save_cart(request, cart):
    if not cart:
        request.session.pop("cart", None)
    else:
        request.session["cart"] = cart

    request.session.modified = True


def calculate_cart(cart):
    items = []
    total_quantity = 0
    total_price = 0

    for product_id, quantity in cart.items():
        quantity = int(quantity)

        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            continue

        subtotal = product.price * quantity

        items.append({
            "product": product,
            "quantity": quantity,
            "subtotal": subtotal
        })

        total_quantity += quantity
        total_price += subtotal

    return items, total_price, total_quantity


# ------------------ AFFICHAGE PANIER ------------------

def cart_detail(request):
    cart = get_cart(request)

    items, total_price, total_quantity = calculate_cart(cart)

    # Produits recommandés (exclure ceux du panier)
    recommended_products = Product.objects.exclude(id__in=cart.keys())[:12]

    # Produits récents (simulation "vu récemment")
    recently_viewed = Product.objects.all().order_by('-id')[:12]

    return render(request, "panier/cart.html", {
        "items": items,
        "total": total_price,
        "total_quantity": total_quantity,
        "recommended_products": recommended_products,
        "recently_viewed": recently_viewed
    })
# ------------------ AJOUT AU PANIER (REDIRECT) ------------------

def add_to_cart(request, product_id):
    cart = get_cart(request)

    try:
        Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return redirect('product:product_list')

    product_id = str(product_id)
    cart[product_id] = cart.get(product_id, 0) + 1

    save_cart(request, cart)

    return redirect('product:product_detail', pk=product_id)


# ------------------ AJAX AJOUT ------------------

def add_to_cart_ajax(request):
    if request.method == "POST":

        data = json.loads(request.body)

        product_id = str(data.get("product_id"))
        quantity = int(data.get("quantity", 1))

        try:
            Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return JsonResponse({"success": False}, status=404)

        cart = request.session.get("cart", {})

        if not isinstance(cart, dict):
            cart = {}

        cart[product_id] = cart.get(product_id, 0) + quantity

        request.session["cart"] = cart
        request.session.modified = True

        return JsonResponse({
            "success": True,
            "total_quantity": sum(cart.values())
        })

    return JsonResponse({"success": False}, status=400)


# ------------------ SUPPRESSION AJAX ------------------

def remove_from_cart(request):
    if request.method == "POST":

        data = json.loads(request.body)
        product_id = str(data.get("product_id"))

        cart = request.session.get("cart", {})

        if product_id in cart:
            del cart[product_id]

        request.session["cart"] = cart
        request.session.modified = True

        # recalcul total
        total_price = 0
        total_quantity = 0

        for pid, qty in cart.items():
            try:
                product = Product.objects.get(id=pid)
                total_price += product.price * qty
                total_quantity += qty
            except Product.DoesNotExist:
                continue

        return JsonResponse({
            "success": True,
            "total_price": total_price,
            "total_quantity": total_quantity
        })

    return JsonResponse({"success": False})


# ------------------ MISE À JOUR QUANTITÉ ------------------

def cart_update_ajax(request):
    data = json.loads(request.body)

    product_id = str(data.get("product_id"))
    quantity = int(data.get("quantity", 1))

    cart = request.session.get("cart", {})

    if product_id in cart:
        cart[product_id] = quantity

    request.session["cart"] = cart
    request.session.modified = True

    total_quantity = sum(int(q) for q in cart.values())
    total_price = 0

    for pid, qty in cart.items():
        try:
            product = Product.objects.get(id=pid)
            total_price += product.price * qty
        except Product.DoesNotExist:
            continue

    return JsonResponse({
    "success": True,
    "total_quantity": total_quantity,
    "total_price": total_price
})


# ------------------ RESET SESSION ------------------

def reset_session(request):
    request.session.flush()
    return redirect('product:product_list')


def replace_product(request, product_id):
    cart = get_cart(request)

    if str(product_id) in cart:
        del cart[str(product_id)]
        save_cart(request, cart)

    return redirect('product:product_list')
