from django.db import models


class Address(models.Model):
    city = models.ForeignKey('City', models.DO_NOTHING, blank=True, null=True)
    street = models.ForeignKey('Street', models.DO_NOTHING, blank=True, null=True)
    house = models.CharField(max_length=50)

    class Meta:
        managed = False
        db_table = 'address'


class Catalog(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'catalog'


class Characteristic(models.Model):
    name = models.CharField(max_length=255)
    unit = models.ForeignKey('Unit', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'characteristic'


class City(models.Model):
    city_name = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'city'


class Delivery(models.Model):
    tariff = models.ForeignKey('Tariff', models.DO_NOTHING, blank=True, null=True)
    conditions = models.TextField()
    contacts = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'delivery'


class Favorite(models.Model):
    user = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)
    product = models.ForeignKey('Product', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'favorite'


class Manufacturer(models.Model):
    brand_name = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'manufacturer'


class OrderItem(models.Model):
    product = models.ForeignKey('Product', models.DO_NOTHING, blank=True, null=True)
    order = models.ForeignKey('Orders', models.DO_NOTHING, blank=True, null=True)
    quantity = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'order_item'


class Orders(models.Model):
    user = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)
    status = models.ForeignKey('Status', models.DO_NOTHING, blank=True, null=True)
    payment_method = models.ForeignKey('PaymentMethod', models.DO_NOTHING, blank=True, null=True)
    payment_status = models.ForeignKey('PaymentStatus', models.DO_NOTHING, blank=True, null=True)
    delivery = models.ForeignKey(Delivery, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'orders'


class PaymentMethod(models.Model):
    method_name = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'payment_method'


class PaymentStatus(models.Model):
    status_name = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'payment_status'


class Product(models.Model):
    name = models.CharField(max_length=255)
    catalog = models.ForeignKey(Catalog, models.DO_NOTHING, blank=True, null=True)
    manufacturer = models.ForeignKey(Manufacturer, models.DO_NOTHING, blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    photo = models.CharField(max_length=255, blank=True, null=True)
    warranty = models.ForeignKey('Warranty', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'product'


class ProductCharacteristic(models.Model):
    characteristic = models.ForeignKey(Characteristic, models.DO_NOTHING, blank=True, null=True)
    product = models.ForeignKey(Product, models.DO_NOTHING, blank=True, null=True)
    value = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'product_characteristic'


class ProductShop(models.Model):
    product = models.ForeignKey(Product, models.DO_NOTHING, blank=True, null=True)
    shop = models.ForeignKey('Shop', models.DO_NOTHING, blank=True, null=True)
    quantity = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'product_shop'


class Review(models.Model):
    user = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)
    product = models.ForeignKey(Product, models.DO_NOTHING, blank=True, null=True)
    photo = models.CharField(max_length=255, blank=True, null=True)
    text = models.TextField()

    class Meta:
        managed = False
        db_table = 'review'


class Shop(models.Model):
    work_hours = models.CharField(max_length=255)
    contacts = models.CharField(max_length=255)
    requisites = models.CharField(max_length=255)
    address = models.ForeignKey(Address, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'shop'


class Status(models.Model):
    status_name = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'status'


class Street(models.Model):
    street_name = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'street'


class Subcategory(models.Model):
    name = models.CharField(max_length=255)
    catalog = models.ForeignKey(Catalog, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'subcategory'


class Tariff(models.Model):
    tariff_name = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'tariff'


class Unit(models.Model):
    unit_name = models.CharField(max_length=50)

    class Meta:
        managed = False
        db_table = 'unit'


class UserShop(models.Model):
    shop = models.ForeignKey(Shop, models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'user_shop'


class Users(models.Model):
    login = models.CharField(unique=True, max_length=255)
    password = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'users'


class Warranty(models.Model):
    period = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'warranty'

