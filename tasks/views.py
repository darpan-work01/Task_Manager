
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.db.models import Q

from .models import Task, Category
from .forms import TaskForm, RegisterForm, ProfileForm, CategoryForm

import calendar
from datetime import date


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('task_list')
    else:
        form = RegisterForm()

    return render(request, 'registration/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('task_list')
        messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()

    return render(request, 'registration/login.html', {'form': form})


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')
    return redirect('task_list')


@login_required
def profile_view(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        form = ProfileForm(instance=request.user)

    return render(request, 'registration/profile.html', {'form': form})


@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user)

    search = request.GET.get('search', '')
    status = request.GET.get('status', '')
    priority = request.GET.get('priority', '')
    category = request.GET.get('category', '')

    if search:
        tasks = tasks.filter(
            Q(title__icontains=search) |
            Q(description__icontains=search)
        )

    if status:
        tasks = tasks.filter(status=status)

    if priority:
        tasks = tasks.filter(priority=priority)

    if category:
        tasks = tasks.filter(category_id=category)

    all_tasks = Task.objects.filter(user=request.user)

    total = all_tasks.count()
    completed = all_tasks.filter(status='Completed').count()

    percentage = round((completed / total) * 100) if total else 0

    context = {
        'tasks': tasks,
        'search': search,
        'selected_status': status,
        'selected_priority': priority,
        'selected_category': category,
        'categories': Category.objects.filter(user=request.user),
        'total_tasks': total,
        'completed_tasks': completed,
        'pending_tasks': all_tasks.filter(status='Pending').count(),
        'progress_tasks': all_tasks.filter(status='In Progress').count(),
        'completion_percentage': percentage,
    }

    return render(request, 'tasks/task_list.html', context)


@login_required
def report_view(request):
    today = date.today()

    tasks = Task.objects.filter(user=request.user)

    total = tasks.count()
    completed = tasks.filter(status='Completed').count()
    pending = tasks.filter(status='Pending').count()
    in_progress = tasks.filter(status='In Progress').count()

    overdue = tasks.filter(
        due_date__lt=today
    ).exclude(status='Completed').count()

    completion_percentage = round(
        (completed / total) * 100
    ) if total else 0

    priority_summary = {
        'High': tasks.filter(priority='High').count(),
        'Medium': tasks.filter(priority='Medium').count(),
        'Low': tasks.filter(priority='Low').count(),
    }

    category_summary = []

    categories = Category.objects.filter(user=request.user)

    for category in categories:
        category_summary.append({
            'name': category.name,
            'count': tasks.filter(category=category).count()
        })

    context = {
        'total_tasks': total,
        'completed_tasks': completed,
        'pending_tasks': pending,
        'progress_tasks': in_progress,
        'overdue_tasks': overdue,
        'completion_percentage': completion_percentage,
        'priority_summary': priority_summary,
        'category_summary': category_summary,
    }

    return render(request, 'tasks/reports.html', context)


@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST, user=request.user)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            messages.success(request, 'Task created successfully!')
            return redirect('task_list')
    else:
        form = TaskForm(user=request.user)

    return render(request, 'tasks/task_form.html', {
        'form': form,
        'title': 'Create New Task'
    })


@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('task_list')
    else:
        form = TaskForm(instance=task, user=request.user)

    return render(request, 'tasks/task_form.html', {
        'form': form,
        'title': 'Update Task'
    })


@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)

    return render(request, 'tasks/task_detail.html', {
        'task': task
    })


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)

    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully!')
        return redirect('task_list')

    return render(request, 'tasks/task_confirm_delete.html', {
        'task': task
    })


@login_required
def category_list(request):
    categories = Category.objects.filter(user=request.user)
    return render(request, 'tasks/category_list.html', {
        'categories': categories
    })


@login_required
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save(commit=False)
            category.user = request.user
            category.save()
            messages.success(request, 'Category created successfully!')
            return redirect('category_list')
    else:
        form = CategoryForm()

    return render(request, 'tasks/category_form.html', {
        'form': form
    })


@login_required
def category_detail(request, pk):
    category = get_object_or_404(
        Category, pk=pk, user=request.user
    )

    return render(request, 'tasks/category_detail.html', {
        'category': category
    })


@login_required
def category_update(request, pk):
    category = get_object_or_404(
        Category, pk=pk, user=request.user
    )

    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)

        if form.is_valid():
            form.save()
            messages.success(request, 'Category updated successfully!')
            return redirect('category_list')
    else:
        form = CategoryForm(instance=category)

    return render(request, 'tasks/category_form.html', {
        'form': form,
        'category': category
    })

@login_required
def category_delete(request, pk):
    category = get_object_or_404(
        Category, pk=pk, user=request.user
    )

    if request.method == 'POST':
        category.delete()
        messages.success(request, 'Category deleted successfully!')
        return redirect('category_list')

    return render(request, 'tasks/category_confirm_delete.html', {
        'category': category
    })


@login_required
def calendar_view(request):
    today = date.today()

    month = int(request.GET.get('month', today.month))
    year = int(request.GET.get('year', today.year))

    if month < 1 or month > 12:
        month = today.month

    tasks = Task.objects.filter(
        user=request.user,
        due_date__year=year,
        due_date__month=month
    )

    month_calendar = calendar.Calendar(firstweekday=6)
    weeks = month_calendar.monthdayscalendar(year, month)

    task_map = {}

    for task in tasks:
        task_map.setdefault(task.due_date.day, []).append(task)

    return render(request, 'tasks/calendar.html', {
        'weeks': weeks,
        'task_map': task_map,
        'month_name': calendar.month_name[month],
        'month': month,
        'year': year,
        'prev_month': 12 if month == 1 else month - 1,
        'prev_year': year - 1 if month == 1 else year,
        'next_month': 1 if month == 12 else month + 1,
        'next_year': year + 1 if month == 12 else year,
    })

@login_required
def settings_view(request):
    return render(request, 'tasks/settings.html')