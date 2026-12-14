from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .forms import TodoListForm, ItemForm
from .models import TodoList, Item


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

@login_required
def list_detail(request, pk):
    todo_list = get_object_or_404(TodoList, pk=pk, owner=request.user)
    if request.method == 'POST':
        form = ItemForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            item.todo_list = todo_list
            item.save()
            return redirect('list_detail', pk=todo_list.pk)
    else:
        form = ItemForm()
    items = todo_list.items.all()
    return render(request, 'todos/list_detail.html',
                  {'todo_list': todo_list, 'items': items, 'form': form})

@login_required
def edit_item (request, pk):
    # the item must sit inside a list that belongs to ME
    item = get_object_or_404(Item, pk=pk, todo_list__owner=request.user)
    if request.method == 'POST':
        form = ItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('list_detail', pk=item.todo_list.pk)
    else:
        form = ItemForm(instance=item)
    return render(request, 'todos/edit_item.html',
                  {'form': form, 'item': item})

@login_required
@require_POST
def toggle_item(request, pk):
    item = get_object_or_404(Item, pk=pk, todo_list__owner=request.user)
    item.is_done = not item.is_done
    item.save()
    return redirect('list_detail', pk=item.todo_list.pk)

@login_required
@require_POST
def delete_item(request, pk):
    item = get_object_or_404(Item, pk=pk, todo_list__owner=request.user)
    list_pk = item.todo_list.pk
    item.delete()
    return redirect('list_detail', pk=list_pk)

