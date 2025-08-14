from django.shortcuts import render,redirect
from .models import *
from django.contrib import messages
from django.contrib.auth.decorators import login_required
import re 
from django.core.paginator import Paginator
# Create your views here.

# @login_required(login_url='log_in')
def index(request):
    cate=Category.objects.all()
    
    cateid=request.GET.get('category')
    
  
    if cateid:
        momo=Momo.objects.filter(category=cateid)
    else:
        momo=Momo.objects.all()
    
    if request.method=='POST':
        name=request.POST['name']
        phone=request.POST['phone']
        email=request.POST['email']
        message=request.POST['message']
        Contact.objects.create(name=name,email=email,message=message,phone=phone)
        return redirect('index')
    
    paginator=Paginator(momo,3)
    n_page=request.GET.get('page')
    data=paginator.get_page(n_page)
    total=data.paginator.num_pages


    
    context={
        'cate':cate,
        'momo':momo,
        'data':data,
        'num':[i+1 for i in range(total)]
    }
    return render(request,'core/index.html',context)

@login_required(login_url='log_in')
def about(request):
    return render(request,'core/about.html')

@login_required(login_url='log_in')
def menu(request):
    return render(request,'core/menu.html')
def contact(request):
    return render(request,'core/contact.html')
def service(request):
    return render(request,'core/services.html')





'''
=========================================================
=========================================================
                         CART
=========================================================
=========================================================
'''

from django.contrib.auth.decorators import login_required
from cart.cart import Cart
@login_required(login_url="log_in")
def cart_add(request, id):
    cart = Cart(request)
    product = Momo.objects.get(id=id)
    cart.add(product=product)
    return redirect("index")


@login_required(login_url="log_in")
def item_clear(request, id):
    cart = Cart(request)
    product = Momo.objects.get(id=id)
    cart.remove(product)
    return redirect("cart_detail")


@login_required(login_url="/log_in")
def item_increment(request, id):
    cart = Cart(request)
    product = Momo.objects.get(id=id)
    cart.add(product=product)
    return redirect("cart_detail")


@login_required(login_url="log_in")
def item_decrement(request, id):
    cart = Cart(request)
    product = Momo.objects.get(id=id)
    cart.decrement(product=product)
    return redirect("cart_detail")


@login_required(login_url="/users/login")
def cart_clear(request):
    cart = Cart(request)
    cart.clear()
    return redirect("cart_detail")


@login_required(login_url="/users/login")
def cart_detail(request):
    return render(request, 'core/cart.html')











print('this is for github testing data')