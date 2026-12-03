from django.urls import path, include
from django.contrib import admin
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('registro/', views.registro, name='registro'),
    path('', views.dashboard, name='dashboard'),
    path('produto/novo/', views.produto_cadastrar, name='produto_cadastrar'),
    path('produto/editar/<int:id>/', views.produto_editar, name='produto_editar'),
    path('produto/excluir/<int:id>/', views.produto_excluir, name='produto_excluir'),
    path('categorias/', views.categoria_listar, name='categoria_listar'),
    path('usuarios/', views.usuario_listar, name='usuario_listar'),
    path('categorias/nova/', views.categoria_cadastrar, name='categoria_cadastrar'),
    path('categorias/editar/<int:id>/', views.categoria_editar, name='categoria_editar'),
    path('categorias/excluir/<int:id>/', views.categoria_excluir, name='categoria_excluir'),
]