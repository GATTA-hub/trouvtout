def cart_context(request):
    cart = request.session.get('cart', {})
    total_quantity = 0
    distinct_items = 0

    if isinstance(cart, dict):
        for key, value in cart.items():
            try:
                if isinstance(value, dict):
                    qty = int(value.get('quantity', 0))
                else:
                    qty = int(value)

                # ✅ CORRECTION ICI
                if qty > 0:
                    total_quantity += qty
                    distinct_items += 1

            except (ValueError, TypeError):
                continue

    return {
        'cart_total_quantity': total_quantity,
        'cart_items_count': distinct_items
    }


