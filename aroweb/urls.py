from django.shortcuts import render
from django.urls import path
from django.contrib import admin 

def index(request):
    return render(request, 'index.html')  # tu plantilla con el código que te pasé

urlpatterns = [
    path('admin/', admin.site.urls),
    path('index/', index, name='index'),
]
