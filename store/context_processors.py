from .models import SiteSetting

def site_settings(request):
    return {"site_settings": SiteSetting.objects.first()}

def cart_count(request):
    cart = request.session.get("cart", {})
    return {"cart_count": sum(int(v) for v in cart.values())}
