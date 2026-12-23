from django.http import HttpResponse
from django.shortcuts import render


def home(request):
    return render(request, 'pages/home.html')


def about(request):
    return HttpResponse("<h1>About Us</h1>")


def product_detail(request, product_id):
    return HttpResponse(
        f"<h1>Product Details</h1>"
        f"<p>Product ID: {product_id}</p>"
    )