from django.http import HttpResponse
from .models import Task

def task_list(request):
    tasks = Task.objects.all()
    return HttpResponse(f"Tasks: {tasks}")
