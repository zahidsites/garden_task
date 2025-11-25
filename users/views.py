from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

# Create your views here.
def signUp(request):
    return render(request, 'signup.html')

def loginForm(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(request, email=email, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, 'login')
            return redirect('home')
        else:
            messages.success(request, 'fail to login')
        
    return render(request, 'login.html')

def logoutForm(request):
    if request.method == 'POST':
        logout(request)
        return redirect('loginform')