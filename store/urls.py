from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                     # /
    path('products/', views.product_list, name='products'),# /products/
    path('about/', views.about, name='about'),             # /about/
    path('contact/', views.contact, name='contact'),       # /contact/
]
