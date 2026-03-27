from django.urls import path
from . import views

app_name = 'livros' 

urlpatterns = [
    path('', views.inicio, name='home'),
    path('inicio/', views.lista_livro, name='lista'),
    path('detalhes/<int:pk>', views.detalhes, name='detalhes'),
    path('criar/', views.criar_livro, name='criar'),
    path('excluir/<int:pk>/', views.excluir_livro, name='excluir'),
    path('editar/<int:pk>/', views.editar_livro, name='editar'),
    #fluxo de empréstimos
    path("emprestimos/", views.lista_emprestimos, name="lista_empretimos"),
    path("emprestimos/<int:livro_id>/", views.emprestar_livros, name="emprestar"),
    path("devolver/<int:pk>/", views.devolver_livro, name="devolver"),
    path("meus-emprestimos/", views.meus_emprestimos, name="meus_emprestimos"),
]