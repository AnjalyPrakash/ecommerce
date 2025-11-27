from django.contrib.auth.models import auth,User
from django.shortcuts import render, redirect
from django.contrib import messages


from .models import *

# Create your views here.

def register(request):
    if request.method=='POST':
        username = request.POST['username']
        f_name=request.POST['fname']
        l_name=request.POST['lname']
        email=request.POST['email']
        pwd=request.POST['password']
        c_pwd=request.POST['cpassword']
        if pwd == c_pwd:
            if User.objects.filter(email=email).exists():
                messages.info(request,'Email already Exists')
                return redirect('/accounts/register')
            else:
                user = User.objects.create_user(username=username,first_name=f_name, last_name=l_name, email=email, password=pwd)
                user.save()
                return redirect('/')
            user = User.objects.create_user(username=username,first_name=f_name, last_name=l_name, email=email, password=pwd)
            user.save()
            return redirect('/')
        else:
            messages.info(request,'Password and Confirm Password are not Same !')
            return redirect('/accounts/register')
    return render(request,'register.html')


def login(request):
    if request.method=='POST':
        username=request.POST['username']
        pwd=request.POST['password']
        login_user=auth.authenticate(username=username,password=pwd)
        if login_user is not None:
            auth.login(request,login_user)
            return redirect('/')
        else:
            messages.info(request, 'Invalid Username or Password !')
            return redirect('/accounts/login')
    return render(request,'login.html')

def logout(request):
    auth.logout(request)
    return redirect('/')