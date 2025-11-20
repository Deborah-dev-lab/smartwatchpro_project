from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm

# List all products
def product_list(request):
    products = Product.objects.all().order_by('-created_at')
    return render(request, "products/product_list.html", {"products": products})

# Add a product
def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm()

    return render(request, "products/product_form.html", {"form": form})

# Product detail page
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "products/product_detail.html", {"product": product})
