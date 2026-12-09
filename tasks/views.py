from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods, require_POST

from .forms import SignupForm, TaskForm
from .models import Task


@require_http_methods(["GET", "POST"])
def signup(request):
    if request.user.is_authenticated:
        return redirect("tasks")
    form = SignupForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        try:
            with transaction.atomic():
                user = form.save()
        except IntegrityError:
            form.add_error("username", "No se pudo registrar ese nombre de usuario.")
        else:
            login(request, user)
            return redirect("tasks")
    return render(request, "tasks/auth.html", {"form": form, "heading": "Crear cuenta"})


@login_required
def task_list(request, completed=False):
    tasks = Task.objects.filter(user=request.user, datecompleted__isnull=not completed)
    tasks = tasks.order_by("-datecompleted", "-pk") if completed else tasks.order_by("-important", "-created", "-pk")
    return render(request, "tasks/list.html", {"tasks": tasks, "completed": completed})


@login_required
@require_http_methods(["GET", "POST"])
def create_task(request):
    form = TaskForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        task = form.save(commit=False)
        task.user = request.user
        task.save()
        messages.success(request, "Tarea creada.")
        return redirect("tasks")
    return render(request, "tasks/form.html", {"form": form})


@login_required
@require_http_methods(["GET", "POST"])
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    form = TaskForm(request.POST if request.method == "POST" else None, instance=task)
    if request.method == "POST" and form.is_valid():
        Task.objects.filter(pk=task.pk, user=request.user).update(**form.cleaned_data)
        messages.success(request, "Cambios guardados.")
        return redirect("task_detail", pk=pk)
    return render(request, "tasks/form.html", {"form": form, "task": task})


@login_required
@require_POST
def complete_task(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    Task.objects.filter(pk=task.pk, user=request.user, datecompleted__isnull=True).update(datecompleted=timezone.now())
    messages.success(request, "Tarea completada.")
    return redirect("completed_tasks")


@login_required
@require_POST
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    destination = "completed_tasks" if task.datecompleted else "tasks"
    task.delete()
    messages.success(request, "Tarea eliminada.")
    return redirect(destination)
