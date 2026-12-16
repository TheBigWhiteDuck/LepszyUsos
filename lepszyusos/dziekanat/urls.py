from django.urls import path

from . import views

urlpatterns = [
    path('', views.lista, name='dziekanat_lista'),
    path('napisz/', views.napisz, name='dziekanat_napisz'),
    path('<int:pk>/', views.szczegoly, name='dziekanat_szczegoly'),
]
