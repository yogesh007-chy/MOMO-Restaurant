from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
import re 
from .forms import ProfileForm
from .models import Profile
from core.models import Order

# Create your views here.

'''
===================================================================================
===================================================================================
                          Authentication Part
===================================================================================
===================================================================================
'''
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
def register(request):
    if request.method=='POST':
        fname=request.POST['first_name']
        lname=request.POST['last_name']
        username=request.POST['username'] #sujan710
        email=request.POST['email_add']
        password=request.POST['password']
        password1=request.POST['password1']
        
        if password1==password:
            if User.objects.filter(username=username).exists():
                messages.error(request,"username  already exists")
                return redirect('register')
            if User.objects.filter(email=email).exists():
                messages.error(request,"email  already exists")
                return redirect('register')
            
            try:
                validate_password(password)
                
                error=[]
                
                if not re.search(r"^(?=.*?[A-Z])(?=.*?[a-z])(?=.*?[0-9])(?=.*?[#?!@$%^&*-]).{8,}$",password):
                    error.append('your password must contain at least one upper okey case')
                    
                if not re.search(r"\d",password): #0-9
                    error.append('your password must contain at least one digit')
                if not error: 
                    User.objects.create_user(first_name=fname,last_name=lname,email=email,username=username,password=password)
                    messages.success(request,"your account is successfully register !!!")
                    return redirect("register")
                else:
                    for i in error:
                        messages.error(request,i)
                        
                    return redirect('register')
            
            except ValidationError as e:
                for error in e.messages:
                    messages.error(request,error)
                return redirect('register')
        else:
            messages.error(request,'your password and confirm password doesnot match')
            return redirect('register')
            
    return render(request,'accounts/register.html')

def log_in(request):
    if request.method=='POST':
        username=request.POST.get('username') #sujan710
        password=request.POST.get('password') #sujan
        remember_me=request.POST.get('remember_me') #on None
        
        
        if not User.objects.filter(username=username).exists():
            messages.error(request,'username is not register yet')
            return redirect('log_in')
            
        
        user=authenticate(username=username,password=password) #
        
        if user is not None:
            login(request,user)
            
            if remember_me:
                request.session.set_expiry(12000000)
            else:
                request.session.set_expiry(0)
            
            next=request.POST.get('next','') #/menu/
            return redirect(next if next else "index")
        else:
            messages.error(request,'password invalid!!!')
            return redirect('log_in')

    next=request.GET.get('next','')   #/menu/ 
        
    return render(request,'accounts/login.html',{'next':next})

def log_out(request):
    logout(request)
    return redirect('index')


@login_required(login_url='log_in')
def change_password(request):
    form=PasswordChangeForm(user=request.user)
    if request.method == 'POST':
        form=PasswordChangeForm(user=request.user,data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'Your password has been change successfully')
            return redirect('log_in')
        
        
    return render(request,'accounts/password_change.html',{'form':form})

@login_required(login_url='log_in')
def profile(request):
    profile,created=Profile.objects.get_or_create(user=request.user)
    form=ProfileForm(instance=profile)

    if request.method == 'POST':
        form=ProfileForm(request.POST,request.FILES,instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
        
    context={
        'form':form
    }
    return render(request,'profile/profile.html',context)

@login_required(login_url='log_in')
def profile_dashboard(request):
    return render(request,'profile/dashboard.html')



@login_required(login_url='log_in')
def my_order(request):
    if request.method == 'POST':
        phone=request.POST['phone']
        address=request.POST['address']
        cart=request.session.get('cart')
        uid=request.session.get('_auth_user_id')
        user=User.objects.get(id=uid)
        for i in cart:
            product=cart[i]['name']
            price=cart[i]['price']
            quantity=cart[i]['quantity']
            total=float(price)*quantity
            image=cart[i]['image']

            order=Order(product=product,user=user,price=price,phone=phone,address=address,image=image,total=total,quantity=quantity)
            order.save()

        request.session['cart']={}
        return redirect('my_order')
    myorder=Order.objects.filter(user=request.user)
    return render(request,'profile/my_order.html',{'myorder':myorder})