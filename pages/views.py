from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse(
        "<h1>Welcome to Django!</h1>" 
        "<p>This is my third Django Page</p>"
        "<p>Django backend run successfully!</p>"
    )


def about(request):
    return HttpResponse("<h1>About Us</h1>")


def product_detail(request, product_id):
    return HttpResponse(
        f"<h1>Product Details</h1>"
        f"<p>Product ID: {product_id}</p>"
    )