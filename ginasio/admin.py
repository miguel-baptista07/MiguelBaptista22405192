from django.contrib import admin

# Register your models here.
from .models import Cliente, Plano, Inscricao

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("nome", "email")
    search_fields = ("nome",)


@admin.register(Plano)
class PlanoAdmin(admin.ModelAdmin):
    list_display = ("nome", "preco")


@admin.register(Inscricao)
class InscricaoAdmin(admin.ModelAdmin):
    list_display = ("cliente", "plano", "data_inicio")