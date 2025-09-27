from django.http import HttpResponse
from .models import Task, Priority, Status
from rest_framework import viewsets
from .serializers import TaskSerializer, PrioritySerializer, StatusSerializer


def task_list(request):
    tasks = Task.objects.all()
    return HttpResponse(f"Tasks: {tasks}")


class TaskViewSet(viewsets.ModelViewSet):
         queryset = Task.objects.all()
         serializer_class = TaskSerializer  

         def get_queryset(self):
             queryset = Task.objects.all()
             status_id = self.request.query_params.get('Status')
             if status_id is not None:
                 queryset = queryset.filter(status_id=status_id)
             return queryset

class StatusViewSet(viewsets.ModelViewSet):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer

class PriorityViewSet(viewsets.ModelViewSet):
    queryset = Priority.objects.all() 
    serializer_class = PrioritySerializer
