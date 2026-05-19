from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required 
from django.contrib.auth.forms import UserCreationForm  # <-- CRITICAL IMPORT
from django.contrib.auth import login, logout                 # <-- CRITICAL IMPORT
from .models import Task

@login_required
def task_list(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        priority = request.POST.get('priority')
        if title:
            Task.objects.create(title=title, user=request.user, priority=priority)
            return redirect('task_list')
    tasks = Task.objects.filter(user=request.user)
    return render(request, 'task_list.html', {'tasks': tasks})            

@login_required
def delete_task(request, pk):
    task = get_object_or_404(Task, id=pk)
    task.delete()
    return redirect('task_list')

@login_required  # Good practice to protect this one too!
def toggle_task(request, pk):
    task = get_object_or_404(Task, id=pk)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()  # Saves the new user to the database
            login(request, user)  # Automatically logs the user in after registration
            return redirect('task_list')  # Redirects to the homepage
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})
# Add this view function at the bottom
def custom_logout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login') # Explicitly forces a jump straight to the login page
    return redirect('task_list') # Safety fallback if someone tries to just type the URL