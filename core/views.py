from django.shortcuts import render, redirect
from core.forms import ProductForm
from django.contrib import messages
from core.models import *
# Create your views here.
def index(request):
    products = Product.objects.all()
    return render(request, 'core/index.html', {'products':products})


def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            print('Added successfully...')
            return redirect('add_product')
        else:
            messages.info("Product not added... Try again!")
    else:
        form = ProductForm()
    return render(request, 'core/add_product.html', {'form':form}) 


def product_desc(request, pk):
    product = Product.objects.get(pk=pk)
    return render(request, 'core/product_desc.html', {'product':product})


def add_to_cart(request, pk):
    product = Product.objects.get(pk=pk)




