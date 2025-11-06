from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Product
from django.shortcuts import render
from .models import Product
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Product, CartItem
from django.http import JsonResponse

class StaffRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff 
    def handle_no_permission(self):
        from django.shortcuts import redirect
        return redirect("login")


class ProductListView(LoginRequiredMixin, StaffRequiredMixin, ListView):
    model = Product
    template_name = "accounts/product_list.html"   # <- antes era products/product_list.html
    context_object_name = "products"
    paginate_by = 10

class ProductCreateView(LoginRequiredMixin, StaffRequiredMixin, CreateView):
    model = Product
    fields = ["name", "description", "price", "image", "stock"]
    template_name = "accounts/product_form.html"
    success_url = reverse_lazy("products:manage")

class ProductUpdateView(LoginRequiredMixin, StaffRequiredMixin, UpdateView):
    model = Product
    fields = ["name", "description", "price", "image", "stock"]
    template_name = "accounts/product_form.html"
    success_url = reverse_lazy("products:manage")

class ProductDeleteView(LoginRequiredMixin, StaffRequiredMixin, DeleteView):
    model = Product
    template_name = "accounts/product_confirm_delete.html"
    success_url = reverse_lazy("products:manage")

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart_item, created = CartItem.objects.get_or_create(
        user=request.user, product=product
    )
    if not created:
        cart_item.quantity += 1
    cart_item.save()
    return redirect("cart")

@login_required
def remove_from_cart(request, item_id):
    try:
        item = CartItem.objects.get(id=item_id, user=request.user)
        item.delete()

        # Recalcular total
        items = CartItem.objects.filter(user=request.user)
        new_total = sum(i.subtotal for i in items)

        return JsonResponse({"success": True, "new_total": new_total})
    except CartItem.DoesNotExist:
        return JsonResponse({"success": False}, status=404)

@login_required
def cart_view(request):
    items = CartItem.objects.filter(user=request.user)
    total = sum(item.product.price * item.quantity for item in items)
    return render(request, "products/cart.html", {"items": items, "total": total})


def store(request):
    """Vista pública de la tienda — muestra todos los productos disponibles."""
    products = Product.objects.all()
    return render(request, "products/store.html", {"products": products})
