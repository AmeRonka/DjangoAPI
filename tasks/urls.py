from django.urls import path
from . import views

urlpatterns = [
    path("", views.task_list, name="task_list"),
    path("users/<int:pk>/", views.user_tasks, name="user_tasks"),
    path("orphans/", views.orphan_tasks, name="orphan_tasks"),
    path("tasks/<int:pk>/edit/", views.edit_task, name="edit_task"),
    path("tasks/<int:pk>/toggle/", views.toggle_task, name="toggle_task"),
    path("tasks/<int:pk>/delete/", views.delete_task, name="delete_task"),
    path("signup/", views.signup, name="signup"),
]
