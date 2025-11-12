from django.shortcuts import get_object_or_404, redirect
from django.views import View
from django.views.generic import TemplateView
from shop.models import Product
from .cart import Cart
from .forms import CartAddProductForm
from .mixins import PostOnlyMixin


class CartAddView(PostOnlyMixin, View):
    def post(self, request, product_id):
        cart = Cart(request)
        product = get_object_or_404(Product, id=product_id)
        form = CartAddProductForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            cart.add(product=product, quantity=cd["quantity"], override_quantity=cd["override"])
        return redirect("cart:cart_detail")


class CartRemoveView(PostOnlyMixin, View):
    def post(self, request, product_id):
        cart = Cart(request)
        product = get_object_or_404(Product, id=product_id)
        cart.remove(product)
        return redirect("cart:cart_detail")


class CartDetailView(TemplateView):
    template_name = "cart/detail.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        cart = Cart(self.request)
        for item in cart:
            item.setdefault(
                "update_quantity_form",
                CartAddProductForm(initial={"quantity": item["quantity"], "override": True}),
            )
        ctx["cart"] = cart
        return ctx
