from django.shortcuts import render

from django.contrib.auth.models import User
from .models import Task
from rest_framework import generics, permissions
from .serializers import RegisterSerializer, TaskSerializer


# Create your views here.
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer

    class TaskListCreate(generics.ListCreateAPIView):
        serializer_class = TaskSerializer
        permission_classes = [permissions.IsAuthenticated]

        def get_queryset(self):
            return Task.objects.filter(user=self.request.user)

        def perform_create(self, serializer):
            serializer.save(user=self.request.user)

    class TaskDetail(generics.RetrieveUpdateDestroyAPIView):
        serializer_class = TaskSerializer
        permission_classes = [permissions.IsAuthenticated]

        def get_queryset(self):
            return Task.objects.filter(user=self.request.user)


class TaskListCreate(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

class TaskDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer