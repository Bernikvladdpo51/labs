from django.shortcuts import render, redirect
from .models import ProductionTask
from .forms import ProductionTaskForm

def index(request):
    tasks = ProductionTask.objects.all().order_by('-created_at')
    return render(request, 'index.html', {'tasks': tasks})

def add_task(request):
    if request.method == 'POST':
        form = ProductionTaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = ProductionTaskForm()

    return render(request, 'add_task.html', {'form': form})
# Create your views here.
