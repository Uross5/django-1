from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseNotAllowed
from django.shortcuts import render
from ..models import Product


def product(request, name):

    try:
        product = Product.objects.get(title=name)
    except Product.DoesNotExist:
        return HttpResponse("Product not found")

    return render(request, "product.html", {"product": product})

