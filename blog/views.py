from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Post
from django.contrib.auth import authenticate, login, logout
from . form import SignupForm
from django.contrib import messages
from . form import BlogForm
# Create your views here.


def index(request):
    femiblog = Post.objects.all()
    
    context = {
        'femiblog': femiblog
    }
    
    return render(request, 'index.html', context)


def fullblog(request, pk):
    gist = Post.objects.get(id=pk)
    
    context = {
        'gist': gist
    }
    
    return render(request, 'fullblog.html', context)

def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request, 'Account Created Successfully')
            user = authenticate(username=user.username, password = form.cleaned_data['password'])
            if user:
                login(request, user)
                return redirect('login')
    else:
        form = SignupForm()
    return render(request, 'signup.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return  redirect ('login')

def create_blog(request):
    form = BlogForm()
    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            blog = form.save(commit=False)
            blog.save()
            messages.success(request, 'Blog Created Successfully')
            return redirect('fullblog', pk=blog.id)
        
        else:
            messages.error(request, 'Error creating Blog')
    return render (request, 'create_blog.html', {'form':form})