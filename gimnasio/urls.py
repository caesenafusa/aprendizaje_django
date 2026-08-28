from django.urls import path
from . import views

app_name = 'gimnasio'

urlpatterns = [
    path('',views.home,name='home'),
    ]