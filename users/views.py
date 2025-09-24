from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets 
from .serializer import TaskSerializer 
from .models import Users

# Create your views here.
# CREACION DEL CRUD 
class UserskView ( viewsets .ModelViewSet):
    serializer_class = TaskSerializer
    queryset = Users.objects.all()
