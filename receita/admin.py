from django.contrib import admin

# Register your models here.
from .models import Receita, Ingrediente

@admin.register(Receita)
class ReceitaAdmin(admin.ModelAdmin):
    list_display = ("nome",)
    search_fields = ("nome",)


@admin.register(Ingrediente)
class IngredienteAdmin(admin.ModelAdmin):
    list_display = ("nome",)