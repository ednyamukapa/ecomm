from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from core.models import *
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout

# Create your views here.
def Login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username, password=password) 

        if user is not None:
            login(request, user)
            return redirect('/')
        messages.info(request, 'Username OR Password Incorrect...')
    return render(request, 'accounts/login.html')

def Register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        confirm_password = request.POST.get('confirm_password')
        password = request.POST.get('password')
        phone = request.POST.get('phone')
        
        if password == confirm_password:
            if User.objects.filter(username=username).exists():
                messages.info(request, 'Username taken')
                return redirect('register')
            else:
                if User.objects.filter(email=email).exists():
                    messages.info(request, 'Email exists')
                    return redirect('register')
                else:
                    user = User.objects.create_user(username=username, email=email, password=password)
                    user.save()
                    data = Customer(user=user, phone=phone)
                    data.save()

                    reg_success = authenticate(username=username, password=password)
                    if reg_success is not None:
                        login(request, user)
                        return redirect('/')
        else:
            messages.info(request, 'Password Mismatch')
            return redirect('register')
    return render(request, 'accounts/register.html')

def Logout(request):
    logout(request)
    return redirect('/')