from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import Question, Choice

# Registrando os modelos para aparecerem no Painel Admin
admin.site.register(Question)
admin.site.register(Choice)
