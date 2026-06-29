from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate,login,logout

def user_login(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request,username=username,password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            error = 'Login yoki parol xato'
    return render(request,'login.html',{'error':error})

@login_required
def dashboard(request):
    return render(request,'dashboard.html')

def user_logout(request):
    logout(request)
    return render(request,'login.html')