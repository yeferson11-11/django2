from django.shortcuts import render, redirect,get_object_or_404
from .models import Tarea
# Create your views here.


#consultar lista tareas
def listar_tareas(request):
    return render(request,'tareas/lista.html',{'tareas':tareas})

#crear la tarea
def crear_tarea(request):
    if request.method == "POST":
        titulo=request.POST['titulo']
        descripcion=request.POST['descripcion']
        Tarea.objects.create(titulo=titulo,descripcion=descripcion)
        return redirect('lista')
    return render(request,'tareas/crear.html')


#editar la tarea

def editar_tarea(request,id):
    tarea=get_object_or_404(Tarea,id=id)
    if request.method == "POST":
        tarea.titulo=request.POST['titulo']
        tarea.descripcion=request.POST['descripcion']
        tarea.estado='estado' in request.POST
        tarea.save()
        return redirect('lista')
    return render(request,'tarea/editar.html',{'tarea':tarea})


#eliminar tarea
def eliminar_tarea(request,id):
    tarea=get_object_or_404(Tarea,id=id)
    tarea.delete()
    return redirect('lista')

#filtro de tareas completadas
def completadas(request):
    tares=Tarea.objects.filter(estado=True)
    return render(request,'tarea/lista.html',{'tarea':tareas})
