from django.contrib import admin

# Register your models here.
from .models import Categoria, Produto, Cliente, Pedido, Item

admin.site.register(Categoria)
admin.site.register(Produto)
admin.site.register(Cliente)
admin.site.register(Pedido)
admin.site.register(Item)