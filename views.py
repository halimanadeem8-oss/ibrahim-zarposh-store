from decimal import Decimal
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db import transaction
from .models import Product, Category, Order, OrderItem

def home(request):
    products = Product.objects.filter(available=True).order_by("-created_at")[:8]
    return render(request, "store/home.html", {"products": products})

def shop(request):
    products = Product.objects.filter(available=True)
    categories = Category.objects.all()
    category = request.GET.get("category")
    if category:
        products = products.filter(category__slug=category)
    return render(request, "store/shop.html", {"products": products, "categories": categories})

def product_detail(request, product_id):
    product = get_object_or_404(Product, pk=product_id, available=True)
    return render(request, "store/product_detail.html", {"product": product})

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, pk=product_id, available=True)
    cart = request.session.get("cart", {})
    key = str(product.id)
    cart[key] = int(cart.get(key, 0)) + 1
    request.session["cart"] = cart
    messages.success(request, f"{product.name} added to your bag.")
    return redirect("cart")

def remove_from_cart(request, product_id):
    cart = request.session.get("cart", {})
    cart.pop(str(product_id), None)
    request.session["cart"] = cart
    return redirect("cart")

def cart(request):
    cart_data = request.session.get("cart", {})
    items, total = [], Decimal("0.00")
    for product_id, quantity in cart_data.items():
        product = Product.objects.filter(pk=product_id, available=True).first()
        if product:
            quantity = int(quantity)
            line_total = product.price * quantity
            total += line_total
            items.append({"product": product, "quantity": quantity, "line_total": line_total})
    return render(request, "store/cart.html", {"items": items, "total": total})

def checkout(request):
    cart_data = request.session.get("cart", {})
    if not cart_data:
        messages.error(request, "Your bag is empty.")
        return redirect("shop")
    products = []
    total = Decimal("0.00")
    for product_id, quantity in cart_data.items():
        product = Product.objects.filter(pk=product_id, available=True).first()
        if product:
            quantity = int(quantity)
            products.append((product, quantity))
            total += product.price * quantity
    if not products:
        return redirect("shop")
    if request.method == "POST":
        required = ["customer_name", "phone", "address", "city"]
        if any(not request.POST.get(field, "").strip() for field in required):
            messages.error(request, "Please complete all required fields.")
        else:
            with transaction.atomic():
                order = Order.objects.create(
                    customer_name=request.POST["customer_name"].strip(),
                    phone=request.POST["phone"].strip(),
                    whatsapp=request.POST.get("whatsapp", "").strip(),
                    email=request.POST.get("email", "").strip(),
                    address=request.POST["address"].strip(),
                    city=request.POST["city"].strip(),
                    postal_code=request.POST.get("postal_code", "").strip(),
                    customer_notes=request.POST.get("customer_notes", "").strip(),
                    payment_method=request.POST.get("payment_method", "Cash on Delivery"),
                    total=total,
                )
                for product, quantity in products:
                    OrderItem.objects.create(order=order, product=product,
                        product_name=product.name, unit_price=product.price, quantity=quantity)
            request.session["cart"] = {}
            return redirect("order_success", order_id=order.id)
    return render(request, "store/checkout.html", {"items": products, "total": total})

def order_success(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    return render(request, "store/order_success.html", {"order": order})
