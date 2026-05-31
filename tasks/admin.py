from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from .models import Task, Category


class TaskInline(admin.TabularInline):
    model = Task
    fields = ["title", "done", "priority", "due_date", "category"]
    extra = 0
    show_change_link = True


admin.site.unregister(User)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    inlines = [TaskInline]


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ["title", "owner", "done", "priority", "due_date", "category"]
    list_filter = ["done", "priority", "owner", "category"]
    search_fields = ["title", "description"]
    autocomplete_fields = ["owner"]
    ordering = ["done", "due_date"]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ["name"]
