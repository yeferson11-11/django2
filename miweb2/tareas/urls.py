from django.urls import path
from .import views

urlpattern=[
    path('',views.listar_tareas,name=name'lista'),
    path('crear/',views.crear_tarea,name='editar'),
    path('editar/<int:id>/',views.editar_tarea,name='editar'),
    path('eleminar/<int:id>/',views.eliminar_tarea,name=completadas),
    path('completadas/'views.completadas,name=completadas'),
]