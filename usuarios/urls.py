from django.urls import path
from . import views

app_name = 'usuarios'

urlpatterns = [
    path('',views.home,name='home'),
    path('lista',views.lista_usuarios,name="lista_usuarios"),
    path('crear_usuario',views.crear_usuario,name="crear_usuario"),
    path('comercio',views.comercio,name="comercio"),
    path('editar/<int:id_usuario>',views.editar_usuario,name="editarusr"),        
    path('actualizar/<int:id_usuario>',views.actualizar_usuario,name="actualizarusr"),
    path('eliminar/<int:id_usuario>',views.eliminar_usuario,name="eliminarusr"),
    path('confirmardel/<int:id_usuario>',views.confirma_del_usuario,name="deleteusr"),        
]