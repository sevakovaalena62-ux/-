from django.contrib import admin
from .models import (
    Address, Catalog, Characteristic, City, Delivery, Favorite,
    Manufacturer, OrderItem, Orders, PaymentMethod, PaymentStatus,
    Product, ProductCharacteristic, ProductShop, Review, Shop,
    Status, Street, Subcategory, Tariff, Unit, UserShop, Users, Warranty
)

admin.site.register(Address)
admin.site.register(Catalog)
admin.site.register(Characteristic)
admin.site.register(City)
admin.site.register(Delivery)
admin.site.register(Favorite)
admin.site.register(Manufacturer)
admin.site.register(OrderItem)
admin.site.register(Orders)
admin.site.register(PaymentMethod)
admin.site.register(PaymentStatus)
admin.site.register(Product)
admin.site.register(ProductCharacteristic)
admin.site.register(ProductShop)
admin.site.register(Review)
admin.site.register(Shop)
admin.site.register(Status)
admin.site.register(Street)
admin.site.register(Subcategory)
admin.site.register(Tariff)
admin.site.register(Unit)
admin.site.register(UserShop)
admin.site.register(Users)
admin.site.register(Warranty)