from django.contrib import admin
from django.urls import path
from dns_app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('products/', views.product_list, name='product_list'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('catalogs/', views.catalog_list, name='catalog_list'),
    path('catalog/<int:pk>/', views.catalog_detail, name='catalog_detail'),
    # корзина
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<int:pk>/', views.cart_add, name='cart_add'),
    path('cart/remove/<int:pk>/', views.cart_remove, name='cart_remove'),
    path('cart/update/<int:pk>/', views.cart_update, name='cart_update'),
    # авторизация
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    # заказы
    path('checkout/', views.checkout, name='checkout'),
    path('orders/', views.orders, name='orders'),
]