def cart(request):
    cart_data = request.session.get('cart', {})
    return {
        'cart_count': sum(cart_data.values()),
    }