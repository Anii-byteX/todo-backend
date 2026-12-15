from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Task
from .serializers import TaskSerializer
# Create your views here.

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    
    def get_queryset(self):
        query_set = Task.objects.all().order_by("-created_at")
        status = self.request.query_params.get("status")
        return query_set.filter(status=status) if status else query_set
    
    @action(detail=True, methods=["patch"])
    def complete(self, request, pk=None):
        task = self.get_object()
        task.status = "completed"
        task.save()
        return Response(self.get_serializer(task).data)