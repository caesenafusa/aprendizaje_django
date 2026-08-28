from django.shortcuts import render
from .models import Usuario
from .forms import usuario_form

# Create your views here.
def home(request):
    return render('request','usuarios/home.html')

def lista_usuarios(request):
    mis_usuarios=Usuario.objects.all()
    data={
        'get_usuario':mis_usuarios
    }    
    return render('request', 'usuarios/lista_usuarios.html',data)

def crear_usuario(request):
    formulario=usuario_form(request.POST, request.FILES)
    if formulario.is_valid():
        formulario.save()
        formulario=usuario_form()
    return render(request,"usuarios/form_usuario.html",
                  {'form':formulario,
                   'msj':"ok"})

def editar_usuario(request, id_usuario):        
    usr = Usuario.objects.get(pk=id_usuario)
    formulario = usuario_form(instance=usr)
    return render(request, "usuarios/editar_usuario.html", {"form": formulario, "usuario": usr})
    
def actualizar_usuario(request, id_usuario):
    usr= Usuario.objects.get(pk=id_usuario)
    formulario = usuario_form(request.POST, instance=usr)
    if formulario.is_valid():
        formulario.save()
    usuarios = Usuario.objects.all()
    return render(request, "usuarios/lista_usuarios.html", {"get_usuario": usuarios})

def eliminar_usuario(request, id_usuario):        
    usr = Usuario.objects.get(pk=id_usuario)
    formulario = usuario_form(instance=usr)
    return render(request, "usuarios/eliminar_usuario.html", {"form": formulario, "usuario": usr})

def confirma_del_usuario(request, id_usuario):
    usr= Usuario.objects.get(pk=id_usuario)
    usr.delete()
    usuarios = Usuario.objects.all()
    return render(request, "usuarios/lista_usuarios.html", {"get_usuario": usuarios})

def comercio():
    pass