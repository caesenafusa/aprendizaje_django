from django.urls import path
from . import views

app_name = 'comercio'

urlpatterns = [
    path('',views.home,name='home'),
    
]