from django.shortcuts import render
from .models import Product
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .form import ProductForm 


def product_list(request):
	products = Product.objects.all()
	return render(request, 'app_blog/bloglist.html', context={'products': products})

def product_detail(request, pk):
	product = Product.objects.get(pk=pk)
	return render(request, 'app_blog/blog_details.html', context= {'product': product})


def edit_product(request, pk):
	product = get_object_or_404(Product, pk=pk)
	if request.method == 'POST':
		form = ProductForm(request.POST, instance=product)
		if form.is_valid():
			form.save()
			return redirect('app_blog:product_list')
	else:
		form = ProductForm(instance=product)
	return render(request, 'app_blog/editblog.html',context= {'form': form})

def delete_product(request, pk):
	product = get_object_or_404(Product, pk=pk)
	if request.method == 'POST':
		product.delete()
		return redirect('app_blog:product_list')
	return render(request, 'app_blog/delete.html', context={'product': product})

def home(request):
	return render(request,'app_blog/bloglist.html',context={})

