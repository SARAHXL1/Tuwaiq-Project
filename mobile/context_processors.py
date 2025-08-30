def cart_items_count(request):
    cart = request.session.get('cart', {})
    total_quantity = sum(cart.values())  # يجمع كل الكميات
    return {'cart_items_count': total_quantity}