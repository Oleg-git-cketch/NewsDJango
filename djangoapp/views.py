
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import logout, login
from django.contrib.auth.decorators import login_required


from .forms import Add_new_form
from .models import Category,  News


# Create your views here.
def home_page(request):
    category = Category.objects.all()
    news = News.objects.all()

    context = {
        'category': category,
        'new': news,
    }

    return render(request, 'home.html', context)

def product_page(request, pk):
    category = Category.objects.all()
    new = News.objects.get(id=pk)

    context = {
        'category': category,
        'new': new,
    }

    return render(request, 'product.html', context)

def category_page(request, pk):
    category = Category.objects.get(id=pk)
    news = News.objects.filter(new_category=category)

    context = {
        'category': category,
        'news': news,
    }

    return render(request, 'category.html', context)

def register_page(request):
    if request.method == 'POST':
        register_form = UserCreationForm(request.POST)

        if register_form.is_valid():
            user = register_form.save()

            return redirect('/')
    else:
        register_form = UserCreationForm()

    context = {
        'register_form': register_form,
    }

    return render(request, 'register.html', context)

def login_page(request):
    if request.method == 'POST':
        login_form = AuthenticationForm(request, request.POST)

        if login_form.is_valid():
            user = login_form.get_user()
            login(request, user)
            return redirect('/')

    else:
        login_form = AuthenticationForm()

    context = {
        'login_form': login_form
    }

    return render(request, 'login.html', context)



def logout_user(request):
    logout(request)
    return redirect('/')


@login_required(login_url='/login')
def add_new_page(request):
    if request.method == 'POST':
        add_new = Add_new_form(request.POST, request.FILES)

        if add_new.is_valid():
            add_new.save()
            return redirect('/')

    else:
        add_new = Add_new_form()

    context = {
        'new_form': add_new
    }

    return render(request, 'add_new.html', context)