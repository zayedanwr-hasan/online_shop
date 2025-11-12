from django.http import HttpResponseNotAllowed

class PostOnlyMixin:
    allowed_methods = ("POST",)

    def dispatch(self, request, *args, **kwargs):
        if request.method not in self.allowed_methods:
            return HttpResponseNotAllowed(self.allowed_methods)
        return super().dispatch(request, *args, **kwargs)
