from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import Produto, Categoria
from .forms import ProdutoForm, CategoriaForm

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/registro.html', {'form': form})

@login_required
def dashboard(request):
    produtos = Produto.objects.all()
    return render(request, 'core/dashboard.html', {'produtos': produtos})

@login_required
def produto_cadastrar(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ProdutoForm()
    return render(request, 'core/produto_form.html', {'form': form, 'acao' : 'Cadastrar'})

@login_required
def produto_editar(request, id):
    produto = get_object_or_404(Produto, id=id)
    if request.method == 'POST':
        form = ProdutoForm(request.POST, instance=produto)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ProdutoForm(instance=produto)
    return render(request, 'core/produto_form.html', {'form': form, 'acao' : 'Editar'})

@login_required
def produto_excluir(request, id):
    produto = get_object_or_404(Produto, id=id)
    if request.method == 'POST':
        produto.delete()
        return redirect('dashboard')
    return render(request, 'core/produto_confirm_delete.html', {'produto': produto})

@login_required
def categoria_listar(request):
    categorias=Categoria.objects.all()
    return render(request, 'core/categoria_listar.html', {'categorias': categorias})

@login_required
def usuario_listar(request):
    usuarios =User.objects.all()
    return render(request, 'core/usuario_listar.html', {'usuarios' : usuarios})

@login_required
def categoria_cadastrar(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('categoria_listar')
    else:
        form = CategoriaForm()
    return render(request, 'core/categoria_form.html', {'form': form, 'acao' : 'Cadastrar'})

@login_required
def categoria_editar(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            return redirect('categoria_listar')
    else:
        form = CategoriaForm(instance=categoria)
    return render(request, 'core/categoria_form.html', {'form': form, 'acao' : 'Editar'})

@login_required
def categoria_excluir(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    if request.method == 'POST':
        categoria.delete()
        return redirect('categoria_listar')
    return render(request, 'core/categoria_confirm_delete.html', {'categoria': categoria})
