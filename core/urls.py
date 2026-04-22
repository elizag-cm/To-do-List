from django.urls import path
from .views import *

app_name = "tarefas"

urlpatterns = [
    path("", ListaTarefasView.as_view(), name="lista_tarefas"),
    path("criar/", CriarTarefa.as_view(), name="criar_tarefa"),
    path("detalhe/<int:pk>/", DetalheTarefa.as_view(), name="detalhe_tarefa"),
    path("editar/<int:pk>/", AtualizarTarefa.as_view(), name="editar_tarefa"),
    path("deletar/<int:pk>/", DeletarTarefa.as_view(), name="deletar_tarefa"),
    path("deletar-todas/", DeletarTodasTarefas.as_view(), name="deletar_todas"),
    path("alternar/<int:pk>/", AlternarConclusaoTarefaView.as_view(), name="alternar_tarefa"),
]