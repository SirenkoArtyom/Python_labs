from django.contrib import admin
from django.urls import path
from django.http import HttpResponse

def home(request):
    return HttpResponse('Привет, Мир! Лабораторная работа №2')

def hello(request):
    return HttpResponse('Привет, Мир! Страница /hello/')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('hello/', hello),
]
