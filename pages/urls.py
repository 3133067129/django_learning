from django.urls import path
from . import views


app_name = 'pages'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path(
        'products/<int:product_id>/',
        views.product_detail,
        name='product_detail'
    ),
]