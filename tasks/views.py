from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.db.models import Count, F, Q
from django.http import HttpResponseForbidden
from django.shortcuts import render, redirect, get_object_or_404
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST
from .models import Task
from .forms import TaskForm


def _can_edit(user, task):
    return user.is_superuser or task.owner_id == user.id


def _redirect_after(request, default_url_name):
    next_url = request.POST.get("next") or request.GET.get("next")
    if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
        return redirect(next_url)
    return redirect(default_url_name)


def _sorted(qs):
    return qs.order_by("done", F("due_date").asc(nulls_last=True), "-priority")


@login_required
def task_list(request):
    if request.user.is_staff:
        users = User.objects.annotate(
            total_tasks=Count("owned_tasks"),
            done_tasks=Count("owned_tasks", filter=Q(owned_tasks__done=True)),
        ).order_by("username")
        orphan_count = Task.objects.filter(owner__isnull=True).count()
        return render(request, "tasks/users_list.html", {
            "users": users,
            "orphan_count": orphan_count,
        })
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user
            task.save()
            return redirect("task_list")
    else:
        form = TaskForm()
    tasks = _sorted(Task.objects.filter(owner=request.user))
    return render(request, "tasks/task_list.html", {"tasks": tasks, "form": form})


@login_required
def user_tasks(request, pk):
    if not request.user.is_staff:
        return HttpResponseForbidden()
    viewed_user = get_object_or_404(User, pk=pk)
    tasks = _sorted(Task.objects.filter(owner=viewed_user))
    return render(request, "tasks/user_tasks.html", {
        "tasks": tasks,
        "viewed_user": viewed_user,
    })


@login_required
def orphan_tasks(request):
    if not request.user.is_staff:
        return HttpResponseForbidden()
    tasks = _sorted(Task.objects.filter(owner__isnull=True))
    return render(request, "tasks/user_tasks.html", {
        "tasks": tasks,
        "viewed_user": None,
    })


@login_required
def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if not _can_edit(request.user, task):
        return HttpResponseForbidden()
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return _redirect_after(request, "task_list")
    else:
        form = TaskForm(instance=task)
    return render(request, "tasks/task_edit.html", {
        "form": form,
        "task": task,
        "next_url": request.GET.get("next", ""),
    })


@login_required
@require_POST
def toggle_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if not _can_edit(request.user, task):
        return HttpResponseForbidden()
    task.done = not task.done
    task.save(update_fields=["done"])
    return _redirect_after(request, "task_list")


@login_required
@require_POST
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if not _can_edit(request.user, task):
        return HttpResponseForbidden()
    task.delete()
    return _redirect_after(request, "task_list")


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("task_list")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})
