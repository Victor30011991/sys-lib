from django.shortcuts import get_object_or_404, render, redirect
from autores.models import Autor
from .forms import AutorChangeForm, AutorCreationForm
from django.db.models import Q

#CRUD = Consultar + R de Leitura + U de Updade + D de delete
def excluir_autor(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    if request.method == "POST":
        autor.delete()
        return redirect("autores:lista")
    return render(
        request,
    "autores/excluir_autor.html",
    {"autor": autor},
    )

def detalhes(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    return render(
      request,
      "detalhes.html",  
      {"autor": autor},
    )
    

def editar_autor(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    if request.method == "POST":
        form = AutorChangeForm(request.POST, instance=autor)
        if form.is_valid():
            form.save()
            return redirect("autores:lista")
    else:
        form = AutorChangeForm(instance=autor)
    return render(
        request,
        "autores/form_autor.html",
        {"form": form, "titulo": "Editar autor"}
    )
        

def lista_autor(request):
    autores = Autor.objects.all()
    # Pega o valor selecionado no <select>
    tipo_selecionado = request.GET.get('tipo_filtro')
    nome_selecionado = request.GET.get("nome")
    
    if tipo_selecionado:
        # Filtra pelo campo 'tipo' (ou o nome que você deu no model)
        autores = autores.filter(tipo_usuario=tipo_selecionado)

    if nome_selecionado:
        autores = autores.filter(
            Q(first_name__icontains=nome_selecionado) |
            Q(last_name__icontains=nome_selecionado)
        )
    context = {
        "autores": autores,
        "tipos_usuario": Autor.TIPO_USUARIO,
    }
    return render(
        request,
        "autores/lista_autores.html",
        context,
    )

    

def inicio(request):
    autores = Autor.objects.all()
    return render(
        request,
        "autores/lista_livros.html",
        {"autores": autores},
    )

def criar_autor(request):
    if request.method == 'POST':
        form = AutorCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('livros:home')
    else:
        form = AutorCreationForm()
    return render(request, 'autores/criar.html', {
        'form': form
    })