from django.shortcuts import render, redirect
from .models import Blog
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def home(request):
    context = {
        'blog': Blog.objects.all()
    }
    return render(request, template_name='home.html', context=context)

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect(home)

    else:
        form = UserCreationForm
        return render(request,'register.html',{'form':form})