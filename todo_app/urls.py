from django.contrib import admin
from django.urls import path,include
from .import views
urlpatterns = [
    path('',views.todo_list),
    path('todo_create/',views.todo_create, name='create'),
]