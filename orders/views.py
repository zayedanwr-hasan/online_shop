from django.views.generic.edit import FormView
from django.shortcuts import render
from cart.cart import Cart
from .forms import OrderCreateForm
from .models import OrderItem

class OrderCreateView(FormView):
    template_name = 'orders/order/create.html'
    form_class = OrderCreateForm

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['cart'] = Cart(self.request)
        return ctx

    def form_valid(self, form):
        cart = Cart(self.request)
        order = form.save()

        for item in cart:
            OrderItem.objects.create(
                order=order,
                product=item['product'],
                price=item['price'],
                quantity=item['quantity'],
            )

        cart.clear()
        return render(self.request, 'orders/order/created.html', {'order': order})
