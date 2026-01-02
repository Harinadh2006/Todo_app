from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Todo
# Create your views here.
def todo_list(request):
    todos = Todo.objects.all()
    context={
        'todos':todos
    }
    return render(request,'todo_list.html',context)
def todo_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        
        Todo.objects.create (
            title = title ,
            description = description,
        )
        return redirect('todo_list')
    return render(request,'todo_form.html')