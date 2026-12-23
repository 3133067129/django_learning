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