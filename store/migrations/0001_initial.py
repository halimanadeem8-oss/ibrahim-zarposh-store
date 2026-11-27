# Generated initial migration for the store app.
import django.utils.timezone
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name="Category", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("name", models.CharField(max_length=100, unique=True)),
            ("slug", models.SlugField(unique=True)),
        ]),
        migrations.CreateModel(name="SiteSetting", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("store_name", models.CharField(default="Ibrahim Zarposh", max_length=120)),
            ("whatsapp_number", models.CharField(default="923040403282", help_text="Use international format without +, spaces or dashes. Example: 923040403282", max_length=30)),
            ("homepage_banner", models.ImageField(blank=True, null=True, upload_to="banners/")),
            ("banner_heading", models.CharField(blank=True, default="Style made for you", max_length=180)),
            ("banner_text", models.CharField(blank=True, default="Discover the latest collection.", max_length=250)),
            ("updated_at", models.DateTimeField(auto_now=True)),
        ]),
        migrations.CreateModel(name="Product", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("name", models.CharField(max_length=180)),
            ("description", models.TextField(blank=True)),
            ("price", models.DecimalField(decimal_places=2, max_digits=10)),
            ("image", models.ImageField(blank=True, null=True, upload_to="products/")),
            ("available", models.BooleanField(default=True)),
            ("created_at", models.DateTimeField(auto_now_add=True)),
            ("category", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to="store.category")),
        ]),
        migrations.CreateModel(name="Order", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("customer_name", models.CharField(max_length=160)),
            ("phone", models.CharField(max_length=30)),
            ("whatsapp", models.CharField(blank=True, max_length=30)),
            ("email", models.EmailField(blank=True, max_length=254)),
            ("address", models.TextField()),
            ("city", models.CharField(max_length=100)),
            ("postal_code", models.CharField(blank=True, max_length=30)),
            ("customer_notes", models.TextField(blank=True)),
            ("payment_method", models.CharField(choices=[("Cash on Delivery", "Cash on Delivery"), ("Bank Transfer", "Bank Transfer"), ("Other", "Other")], default="Cash on Delivery", max_length=40)),
            ("status", models.CharField(choices=[("New", "New"), ("Confirmed", "Confirmed"), ("Dispatched", "Dispatched"), ("Delivered", "Delivered"), ("Cancelled", "Cancelled")], default="New", max_length=20)),
            ("total", models.DecimalField(decimal_places=2, default=0, max_digits=10)),
            ("created_at", models.DateTimeField(default=django.utils.timezone.now)),
        ], options={"ordering": ["-created_at"]}),
        migrations.CreateModel(name="OrderItem", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("product_name", models.CharField(max_length=180)),
            ("unit_price", models.DecimalField(decimal_places=2, max_digits=10)),
            ("quantity", models.PositiveIntegerField(default=1)),
            ("selected_size", models.CharField(blank=True, max_length=50)),
            ("selected_colour", models.CharField(blank=True, max_length=50)),
            ("order", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="items", to="store.order")),
            ("product", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to="store.product")),
        ]),
    ]
