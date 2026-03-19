from django.contrib import admin

# Register your models here.
from .models import Quiz, Pergunta, Resposta

admin.site.register(Quiz)
admin.site.register(Pergunta)
admin.site.register(Resposta)