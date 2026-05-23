
from django.contrib import admin
from django.urls import path
from carregar.views import tela

urlpatterns = [
   
    path('', tela, name = "tela" )
]
