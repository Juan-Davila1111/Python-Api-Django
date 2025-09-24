from django.urls import path, include 
from rest_framework.documentation import include_docs_urls
from rest_framework import routers
from users import views 

# Versiones de APIs 
router = routers.DefaultRouter()
router.register('user', views.UserskView, 'tasks')  # Cambié 'tasks' a 'basename'

urlpatterns = [
    path("api/v1/", include(router.urls)),  # Colocar / al final de v1 
    path("docs/", include_docs_urls(title="Tasks API"))
]

