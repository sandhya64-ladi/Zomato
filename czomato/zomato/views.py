from django.shortcuts import render,HttpResponse,redirect
from django.shortcuts import render
from .forms import ProductForm,OrderForm,CustomerForm
from .models import Product,Order,Customer
def add_product(request):
    if(request.method)=='POST':
       product=ProductForm(request.POST)
       if product.is_valid():
           product.save()
           return redirect('product_list')
    else:
        product=ProductForm()
    return render(request, 'product.html',{'product':product})

def product_details(request):
    product=Product.objects.all()
    return render(request,'product_list.html',{'product':product})    

def add_order(request):
    if(request.method)=='POST':
        order=OrderForm(request.POST)
        if order.is_valid():
           order.save()
           return redirect('order_list')
    else:
        order=OrderForm()
    return render(request, 'order.html',{'order':order})

def order_details(request):
    order=Order.objects.all()
    return render(request,'order_list.html',{'order':order})    

def customer_details(request):
    if(request.method)=='POST':
       customer=CustomerForm(request.POST)
       if customer.is_valid():
           customer.save()
           return redirect('customer')
    else:
        customer=CustomerForm()
    return render(request, 'customer.html',{'customer':customer})
def main(request):
    return render(request,'main.html') 

def search(request):
    return render(request,'search.html')

def getid(request):
    s=request.GET['search']
    customer=Customer.objects.filter(cusId=s)
    return render(request,'result.html',{'res':customer})

