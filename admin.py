from django.contrib import admin
from .models import SiteSetting, Category, Product, Order, OrderItem

@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    list_display = ("store_name", "whatsapp_number", "updated_at")
    fieldsets = (
        ("Store contact", {"fields": ("store_name", "whatsapp_number")}),
        ("Homepage banner", {"fields": ("homepage_banner", "banner_heading", "banner_text")}),
    )
    def has_add_permission(self, request):
        return not SiteSetting.objects.exists()
    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "available")
    list_filter = ("available", "category")
    search_fields = ("name", "description")
    list_editable = ("price", "available")

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product", "product_name", "unit_price", "quantity", "selected_size", "selected_colour")
    can_delete = False

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "customer_name", "phone", "city", "total", "status", "created_at")
    list_filter = ("status", "payment_method", "created_at")
    search_fields = ("customer_name", "phone", "whatsapp", "email", "address", "city")
    readonly_fields = ("created_at", "total")
    list_editable = ("status",)
    inlines = [OrderItemInline]
    fieldsets = (
        ("Customer details", {"fields": ("customer_name", "phone", "whatsapp", "email")}),
        ("Delivery details", {"fields": ("address", "city", "postal_code", "customer_notes")}),
        ("Order information", {"fields": ("payment_method", "status", "total", "created_at")}),
    )
