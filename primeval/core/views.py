from pickle import TRUE
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .forms import (LoginForm, RegisterForm, SignupForm)

from .models import (Bidang_K3, Lhpp, 
#    Equipment, 
    Company, Equipment, Riksa, Suket)

# Create your views here.
def test_view(request):
    return render(request, 'core/data.html')   ## in templates folder

def home_view(request):
    return render(request, 'core/home.html')   ## in templates folder

#@login_required(login_url='login')
def template_view(request):
    bidangs = Bidang_K3.objects.all()
    lhpps = Lhpp.objects.all()
    context = {'lhpps': lhpps, 'bidangs': bidangs}
    return render(request, 'core/template.html', context)   ## in templates folder

#@login_required(login_url='login')
def company_view(request):
    page = 'company'
    if request.user.is_authenticated:
        companies = Company.objects.all()
        context = {'companies': companies}
        return render(request, 'core/company.html', context)   ## in templates folder

    if request.method == 'POST':
        #username= request.POST['username']
        email = request.POST.get('email').lower()
        password = request.POST.get('password')

        try:
            user = User.objects.get(email=email)
        except:
            messages.error(request, 'User does not exist')

        #user = auth.authenticate(request, username=username, email=email, password=password)
        user = authenticate(request, email=email, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Username OR password does not exit')

    return redirect('login')

#@login_required(login_url='login')
def equipment_view(request):
    equipments = Equipment.objects.all()
    lhpps = Lhpp.objects.all()
    companies = Company.objects.all()
    context = {'equipments': equipments, 'lhpps':lhpps, 'companies': companies}
    return render(request, 'core/equipment.html', context)   ## in templates folder

#@login_required(login_url='login')
def equipment_change_view(request, equipment_id):
    equipment = Equipment.objects.get(id=equipment_id)
    lhpps = Lhpp.objects.all()
    companies = Company.objects.all()
    context = {'equipment': equipment, 'lhpps':lhpps, 'companies': companies}
    return render(request, 'core/equipment_change.html', context)   ## in templates folder

#@login_required(login_url='login')
def riksa_view(request):
    riksas = Riksa.objects.all()
    context = {'riksas': riksas}
    return render(request, 'core/riksa.html', context)   ## in templates folder

#@login_required(login_url='login')
def suket_view(request):
    sukets = Suket.objects.all()
    context = {'sukets': sukets}
    return render(request, 'core/suket.html', context)   ## in templates folder

def config_view(request):
    return render(request, 'core/config.html')   ## in templates folder

def login_view(request):
    page = 'login'
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username= request.POST['username']
        email = request.POST.get('email').lower()
        password = request.POST['password']

        try:
            user = User.objects.get(email=email)
        except:
            messages.error(request, 'User does not exist')

        #user = auth.authenticate(request, username=username, email=email, password=password)
        #user = authenticate(request, email=email, password=password)
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Username OR password does not exist')
            return redirect('login')

    context = {'page': page}
#    return render(request, 'base/login_register.html', context)
    return render(request, 'accounts/login.html')   ## in templates folder
    
def register_view(request):
    if request.method=="POST":
        user_name=request.POST['username']
        email_input=request.POST['email']
        password_1=request.POST['password1']
        password_2=request.POST['password2']

        form={}
        form['username']=user_name
        form['username_error']="please change usernam"
        form['email']=email_input
        form['email_error']="email error"
        form['password1']=password_1
        form['password1_error']="password1 error"
        form['password2']=password_2
        form['password2_error']="password2 error"
        
        context={'form': form}

        if password_1==password_2:
            if User.objects.filter(email=email_input).exists():
                messages.info(request,'email already exist')
                return redirect('register')
            elif (User.objects.filter(username=user_name).exists() or User.objects.filter(email=email_input).exists() ):
                messages.info(request,'Usename already taken')
                return render(request,'accounts/register.html',context)            
            else:
                user=User.objects.create_user(username=user_name,email=email_input,password=password_1)
                user.save()
                messages.info(request,'Account created successfully!!')
                #return render(request,'accounts/login.html')
                return redirect(request,'accounts/login.html',context)
        else:
            messages.info(request,'Both passwords do not match')
            return render(request,'accounts/register.html',context)
    else:
        return render(request,'accounts/register.html',context)

def logout_view(request):
    logout(request)
    #return render(request, 'core/home.html')   ## in templates folder
    return redirect(request, 'core/home.html')   ## in templates folder

def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            user.refresh_from_db()
            user.profile.birth_date = form.cleaned_data.get('birth_date')
            user.save()
            username = form.cleaned_data.get('username')
            raw_password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=raw_password)
            login(request, user)
            return redirect('home')
    else:
        form = SignupForm()
        
    context = { 'form': form }
    return render(request, 'accounts/register.html', context)
