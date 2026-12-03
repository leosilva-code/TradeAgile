from django.db import models
from django.contrib.auth.models import User

class Categoria(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)
   
    def __str__(self):
        return self.nome
   
class Produto(models.Model):
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    nome = models.CharField(max_length=200)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    quantidade_estoque = models.IntegerField(default=0)
    data_insercao = models.DateTimeField(auto_now_add=True)
   
    def __str__(self):
        return self.nome
   
class MovimentacaoEstoque(models.Model):
    TIPOS_CHIOICES = (
        ('E', 'Entrada'),
        ('S', 'Saída'),
    )
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    tipo = models.CharField(max_length=1, choices=TIPOS_CHIOICES)
    quantidade = models.IntegerField()
    data = models.DateTimeField(auto_now_add=True)
    responsavel = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
   
    def __str__(self):
        return f"{self.get_tipo_display()} - {self.produto.nome}"