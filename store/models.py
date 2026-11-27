from django.db import models
from django.utils import timezone

class SiteSetting(models.Model):
    store_name = models.CharField(max_length=120, default="Ibrahim Zarposh")
    whatsapp_number = models.CharField(max_length=30, default="923040403282",
        help_text="Use international format without +, spaces or dashes. Example: 923040403282")
    homepage_banner = models.ImageField(upload_to="banners/", blank=True, null=True)
    banner_heading = models.CharField(max_length=180, blank=True, default="Style made for you")
    banner_text = models.CharField(max_length=250, blank=True, default="Discover the latest collection.")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Store settings"
        verbose_name_plural = "Store settings"

    def __str__(self):
        return "Store settings"

    @classmethod
    def current(cls):
        obj = cls.objects.first()
        if obj is None:
            obj = cls.objects.create(whatsapp_number="923040403282")
        return obj

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=180)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to="products/", blank=True, null=True)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name

class Order(models.Model):
    STATUS_CHOICES = [
        ("New", "New"), ("Confirmed", "Confirmed"), ("Dispatched", "Dispatched"),
        ("Delivered", "Delivered"), ("Cancelled", "Cancelled"),
    ]
    PAYMENT_CHOICES = [
        ("Cash on Delivery", "Cash on Delivery"),
        ("Bank Transfer", "Bank Transfer"),
        ("Other", "Other"),
    ]
    customer_name = models.CharField(max_length=160)
    phone = models.CharField(max_length=30)
    whatsapp = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField()
    city = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=30, blank=True)
    customer_notes = models.TextField(blank=True)
    payment_method = models.CharField(max_length=40, choices=PAYMENT_CHOICES, default="Cash on Delivery")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="New")
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Order #{self.pk} — {self.customer_name}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    product_name = models.CharField(max_length=180)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)
    selected_size = models.CharField(max_length=50, blank=True)
    selected_colour = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.product_name} × {self.quantity}"
