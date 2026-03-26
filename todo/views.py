from django.shortcuts import render,redirect
from .models import Task
from .form import TaskForm

# Create your views here.

def index(request):
    tasks = Task.objects.all()
    form = TaskForm()

    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')

    return render(request,'todo/index.html',{'tasks':tasks, 'form':form})

def update_task(request,task_id):
    task = Task.objects.get(id = task_id)
    form = TaskForm(instance=task)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('/')

    return render(request,'todo/index.html',{'form':form})

def delete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    form = TaskForm()
    if task and request.method == 'POST':
        task.delete()
        return redirect('/')
    return render(request,'todo/index.html',{'task':task, 'form':form})