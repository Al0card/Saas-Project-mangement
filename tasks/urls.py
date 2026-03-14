from django.urls import path
from . import views

urlpatterns = [
    #http://127.0.0.1:8000/tasks/hello
    path('', views.index, name="tasks"),
    path('add', views.add_task, name="add_tasks"),
    path("edit/", views.edit_task, name = "edit_task"),
]