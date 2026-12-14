from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect, get_object_or_404

from .forms import TodoListForm
from .models import TodoList


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

@login_required
def home(request):
    # only MY lists
    lists = TodoList.objects.filter(owner=request.user)
    if request.method == 'POST':
        form = TodoListForm(request.POST)
        if form.is_valid():
            new_list = form.save(commit=False)
            new_list.owner = request.user
            new_list.save()
            return redirect('home')
    else:
        form = TodoListForm()
    return render (request, 'todos/home.html', {'lists': lists, 'form': form})

@login_required
def rename_list(request, pk):
    todo_list = get_object_or_404(TodoList, pk=pk, owner=request.user)
    if request.method == 'POST':
        form = TodoListForm(request.POST, instance=todo_list)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = TodoListForm(instance=todo_list)
    return render(request, 'todos/rename_list.html',
                  {'form': form, 'todo_list': todo_list})

@login_required
def delete_list(request, pk):
    todo_list = get_object_or_404(TodoList, pk=pk, owner=request.user)
    if request.method == 'POST':
        todo_list.delete()
        return redirect('home')
    # GET = show the "Are you done?" page first
    return render(request, 'todos/delete_list.html', {'todo_list': todo_list})