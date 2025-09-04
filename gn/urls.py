from django.urls import path
from . import views

app_name = 'gn'

urlpatterns = [
    path('', views.play, name='play'),
    path('reset/', views.reset, name='reset'),
]