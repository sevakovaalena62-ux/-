from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.utils import timezone
from .models import (
    Product, Catalog, Manufacturer, Status, PaymentMethod,
    PaymentStatus, Delivery, Shop, ProductShop, Orders, OrderItem,
    Users as CustomUser
)


# ========== ГЛАВНАЯ ==========
def index(request):
    products = Product.objects.all()[:6]
    return render(request, 'dns_app/index.html', {'products': products})


# ========== КАТАЛОГ ==========
def product_list(request):
    products = Product.objects.all().select_related('catalog', 'manufacturer', 'warranty')

    search = request.GET.get('search', '')
    if search:
        products = products.filter(name__icontains=search)

    catalog_id = request.GET.get('catalog', '')
    if catalog_id:
        products = products.filter(catalog_id=catalog_id)

    manufacturer_id = request.GET.get('manufacturer', '')
    if manufacturer_id:
        products = products.filter(manufacturer_id=manufacturer_id)

    price_min = request.GET.get('price_min', '')
    if price_min:
        try:
            products = products.filter(price__gte=float(price_min))
        except ValueError:
            pass

    price_max = request.GET.get('price_max', '')
    if price_max:
        try:
            products = products.filter(price__lte=float(price_max))
        except ValueError:
            pass

    sort = request.GET.get('sort', '')
    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')
    elif sort == 'name':
        products = products.order_by('name')

    catalogs = Catalog.objects.all()
    manufacturers = Manufacturer.objects.all()

    return render(request, 'dns_app/product_list.html', {
        'products': products,
        'catalogs': catalogs,
        'manufacturers': manufacturers,
        'search': search,
        'catalog_id': catalog_id,
        'manufacturer_id': manufacturer_id,
        'price_min': price_min,
        'price_max': price_max,
        'sort': sort,
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    characteristics = product.productcharacteristic_set.all()
    reviews = product.review_set.all()
    return render(request, 'dns_app/product_detail.html', {
        'product': product,
        'characteristics': characteristics,
        'reviews': reviews,
    })


def catalog_list(request):
    catalogs = Catalog.objects.all()
    return render(request, 'dns_app/catalog_list.html', {'catalogs': catalogs})


def catalog_detail(request, pk):
    catalog = get_object_or_404(Catalog, pk=pk)
    products = catalog.product_set.all()
    return render(request, 'dns_app/catalog_detail.html', {
        'catalog': catalog,
        'products': products,
    })


# ========== КОРЗИНА ==========
def cart_add(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart = request.session.get('cart', {})
    cart[str(pk)] = cart.get(str(pk), 0) + 1
    request.session['cart'] = cart
    messages.success(request, f'Товар «{product.name}» добавлен в корзину!')
    return redirect('cart_detail')


def cart_remove(request, pk):
    cart = request.session.get('cart', {})
    cart.pop(str(pk), None)
    request.session['cart'] = cart
    messages.success(request, 'Товар удалён из корзины')
    return redirect('cart_detail')


def cart_update(request, pk):
    cart = request.session.get('cart', {})
    try:
        qty = int(request.POST.get('quantity', 1))
    except (ValueError, TypeError):
        qty = 1
    if qty > 0:
        cart[str(pk)] = qty
    else:
        cart.pop(str(pk), None)
    request.session['cart'] = cart
    return redirect('cart_detail')


def cart_detail(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0
    for pid, qty in cart.items():
        product = Product.objects.filter(pk=pid).first()
        if product:
            subtotal = product.price * qty
            total += subtotal
            items.append({'product': product, 'quantity': qty, 'subtotal': subtotal})
    return render(request, 'dns_app/cart.html', {
        'items': items,
        'total': total
    })


# ========== АВТОРИЗАЦИЯ ==========
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Добро пожаловать, {username}!')
            return redirect('index')
        else:
            messages.error(request, 'Неверный логин или пароль')

    return render(request, 'dns_app/login.html')


def user_logout(request):
    logout(request)
    messages.success(request, 'Вы вышли из системы')
    return redirect('index')


# ========== ОФОРМЛЕНИЕ ЗАКАЗА ==========
def checkout(request):
    if request.method == 'GET':
        cart = request.session.get('cart', {})
        if not cart:
            messages.error(request, 'Корзина пуста!')
            return redirect('cart_detail')

        items = []
        total = 0
        for pid, qty in cart.items():
            product = Product.objects.filter(pk=pid).first()
            if product:
                subtotal = float(product.price) * qty
                total += subtotal
                items.append({
                    'product': product,
                    'quantity': qty,
                    'subtotal': subtotal
                })

        shops = Shop.objects.select_related(
            'address__city', 'address__street'
        ).all()

        return render(request, 'dns_app/checkout.html', {
            'items': items,
            'total': total,
            'shops': shops
        })

    elif request.method == 'POST':
        cart = request.session.get('cart', {})
        if not cart:
            messages.error(request, 'Корзина пуста!')
            return redirect('cart_detail')

        if not request.user.is_authenticated:
            messages.error(request, 'Для оформления заказа необходимо войти в систему')
            return redirect('login')

        try:
            shop_id = request.POST.get('shop_id')
            card_number = request.POST.get('card_number')

            if not shop_id:
                messages.error(request, 'Выберите магазин (ПВЗ)')
                return redirect('checkout')

            card_digits = card_number.replace(' ', '')
            if len(card_digits) != 12 or not card_digits.isdigit():
                messages.error(request, 'Номер карты должен содержать 12 цифр')
                return redirect('checkout')

            status_new, _ = Status.objects.get_or_create(status_name='Обработан')
            payment_method_card, _ = PaymentMethod.objects.get_or_create(method_name='Банковская карта')
            payment_status_paid, _ = PaymentStatus.objects.get_or_create(status_name='Оплачено')

            total = 0
            for pid, qty in cart.items():
                product = Product.objects.filter(pk=pid).first()
                if product:
                    total += float(product.price) * qty

            shop = Shop.objects.filter(pk=shop_id).first()
            if not shop:
                messages.error(request, 'Магазин не найден')
                return redirect('checkout')

            delivery = Delivery.objects.create(
                contacts=f'ПВЗ: {shop.address.city.city_name}, {shop.address.street.street_name}, {shop.address.house}',
                conditions=f'Самовывоз из магазина {shop.contacts}'
            )

            custom_user = CustomUser.objects.filter(login=request.user.username).first()
            if not custom_user:
                custom_user = CustomUser.objects.create(
                    login=request.user.username,
                    password='hashed'
                )

            order = Orders.objects.create(
                user=custom_user,
                status=status_new,
                payment_method=payment_method_card,
                payment_status=payment_status_paid,
                delivery=delivery,
            )

            for pid, qty in cart.items():
                product = Product.objects.filter(pk=pid).first()
                if product:
                    OrderItem.objects.create(
                        product=product,
                        order=order,
                        quantity=qty
                    )

                    product_shop = ProductShop.objects.filter(
                        product=product,
                        shop=shop
                    ).first()
                    if product_shop:
                        product_shop.quantity = max(0, product_shop.quantity - qty)
                        product_shop.save()

            request.session['cart'] = {}

            messages.success(request, f'✅ Заказ #{order.id} успешно оформлен на сумму {total:.2f} ₽! Статус: Обработан')
            return redirect('orders')

        except Exception as e:
            messages.error(request, f'Ошибка при оформлении заказа: {str(e)}')
            return redirect('checkout')


# ========== МОИ ЗАКАЗЫ ==========
def orders(request):
    if not request.user.is_authenticated:
        messages.error(request, 'Для просмотра заказов необходимо войти в систему')
        return redirect('login')

    custom_user = CustomUser.objects.filter(login=request.user.username).first()

    if custom_user:
        user_orders = Orders.objects.filter(user=custom_user).order_by('-id')
    else:
        user_orders = Orders.objects.none()

    orders_data = []
    for order in user_orders:
        items = OrderItem.objects.filter(order=order).select_related('product')
        items_data = []
        total = 0
        for item in items:
            subtotal = item.quantity * item.product.price
            total += subtotal
            items_data.append({
                'product': item.product,
                'quantity': item.quantity,
                'price': item.product.price,
                'subtotal': subtotal
            })

        orders_data.append({
            'order': order,
            'items': items_data,
            'total': total
        })

    return render(request, 'dns_app/orders.html', {
        'orders_data': orders_data
    })