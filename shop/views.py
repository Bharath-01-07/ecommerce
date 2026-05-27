from django.shortcuts import render, redirect
from .models import Product

cart_items = []

# HOME PAGE

def home(request):

    return render(request, 'home.html')


# PRODUCTS PAGE

def products(request):

    all_products = Product.objects.all()

    return render(request,
                  'products.html',
                  {'products': all_products})


# ADD PRODUCT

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


# ADD TO CART

def add_to_cart(request, product_id):

    product = Product.objects.get(id=product_id)

    cart_items.append(product)

    return redirect('/cart/')


# CART PAGE

def cart(request):

    total = 0

    for item in cart_items:

        total += item.price

    return render(request,
                  'cart.html',
                  {
                      'cart_items': cart_items,
                      'total': total
                  })


# REMOVE FROM CART

def remove_from_cart(request, product_id):

    product = Product.objects.get(id=product_id)

    if product in cart_items:

        cart_items.remove(product)

    return redirect('/cart/')