from django.shortcuts import get_object_or_404, render
from django.views.generic import ListView , DetailView
from .models import Category, Product
from cart.forms import CartAddProductForm
# Create your views here.

class ProductListView(ListView):
    model = Product
    template_name = 'shop/product/list.html'
    context_object_name = "products"

    def get_queryset(self):
        qs= Product.objects.filter(available=True).select_related('category')
        category_slug = self.kwargs.get("category_slug")
        if category_slug:
            qs=qs.filter(category__slug=category_slug)
            return qs
        
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["categories"] = Category.objects.all()
        ctx["category"] = None
        slug = self.kwargs.get("category_slug")
        if slug:
            ctx["category"] = get_object_or_404(Category, slug=slug)
        return ctx
    
class ProductDetailView(DetailView):
    model = Product
    template_name = "shop/product/detail.html"
    context_object_name = "product"
    pk_url_kwarg = "id"
    slug_url_kwarg = "slug"
    queryset = Product.objects.filter(available=True).select_related("category")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["cart_product_form"] = CartAddProductForm()
        return ctx    