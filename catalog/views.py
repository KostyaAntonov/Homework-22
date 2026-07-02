from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
from .forms import ContactForm


def home(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})


def contacts(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('catalog:contacts')
    else:
        form = ContactForm()
    return render(request, 'contacts.html', {'form': form})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {'product': product})
