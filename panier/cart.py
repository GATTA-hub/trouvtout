def get_cart(request):
    cart = request.session.get("cart", {})
    if not isinstance(cart, dict):
        cart = {}
    return cart


def save_cart(request, cart):
    request.session["cart"] = cart
    request.session.modified = True


def calculate_cart(cart, products):
    total_price = 0
    total_quantity = 0

    items = []

    for product_id, item in cart.items():
        product = products.get(id=product_id)
        if product:
            quantity = item.get("quantity", 1)
            subtotal = product.price * quantity

            items.append({
                "product": product,
                "quantity": quantity,
                "subtotal": subtotal
            })

            total_price += subtotal
            total_quantity += quantity

    return items, total_price, total_quantity