from django.shortcuts import render

# Create your views here.

from .models import Product

def home(request):
    # show first 3 products in the carousel
    featured_products = Product.objects.all()[:3]
    return render(request, 'home.html', {'featured_products': featured_products})

def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')
