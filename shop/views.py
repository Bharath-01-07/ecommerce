from django.shortcuts import render
from .models import Product

def home(request):
    return render(request, 'home.html')

def products(request):

    all_products = Product.objects.all()

    return render(request, 'products.html', {'products': all_products})

def cart(request):
    return render(request, 'cart.html')

def add_product(request):

    if request.method == "POST":

        product_name = request.POST['name']
        product_price = request.POST['price']
        product_description = request.POST['description']

        Product.objects.create(
            name=product_name,
            price=product_price,
            description=product_description
        )

    return render(request, 'add_product.html')