from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Task
from .forms import TaskForm
from datetime import date
from .models import Task
from django.shortcuts import render


@login_required
def dashboard(request):
    filter_type = request.GET.get('filter', 'all')

    tasks = Task.objects.filter(user=request.user)

    today = date.today()

    if filter_type == 'completed':
        tasks = tasks.filter(completed=True)

    elif filter_type == 'pending':
        tasks = tasks.filter(completed=False)

    elif filter_type == 'today':
        tasks = tasks.filter(due_date=today)

    elif filter_type == 'overdue':
        tasks = tasks.filter(due_date__lt=today, completed=False)

    tasks = tasks.order_by('-created_at')

    return render(request, 'tasks/dashboard.html', {
        'tasks': tasks,
        'filter_type': filter_type
    })


def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        user = User.objects.create_user(username=username, password=password)
        user.save()

        messages.success(request, "Account created successfully!")
        return redirect('login')

    return render(request, 'tasks/register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid credentials")
            return redirect('login')

    return render(request, 'tasks/login.html')


@login_required
def create_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('dashboard')
    else:
        form = TaskForm()

    return render(request, 'tasks/task_form.html', {'form': form})


@login_required
def update_task(request, pk):
    task = Task.objects.get(id=pk, user=request.user)

    form = TaskForm(instance=task)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect('dashboard')

    return render(request, 'tasks/task_form.html', {'form': form})


@login_required
def delete_task(request, pk):
    task = Task.objects.get(id=pk, user=request.user)

    if request.method == 'POST':
        task.delete()
        return redirect('dashboard')

    return render(request, 'tasks/task_delete.html', {'task': task})



def logout_view(request):
    logout(request)
    return redirect('login')