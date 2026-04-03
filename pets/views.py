from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm, LoginForm

def home(request):
    return render(request, 'pets/home.html')

def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Xoş gəldin, {user.username}! Qeydiyyat uğurla tamamlandı.')
            return redirect('home')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = RegisterForm()
    
    return render(request, 'pets/register.html', {'form': form})

def user_login(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Hos geldin, {username}!')
                return redirect('home')
        else:
            messages.error(request, 'İstifadəçi adı və ya şifrə yanlışdır.')
    else:
        form = LoginForm()
    
    return render(request, 'pets/login.html', {'form': form})

def user_logout(request):
    logout(request)
    messages.info(request, 'Siz uğurla çıxış etdiniz.')
    return redirect('home')
