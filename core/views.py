from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse, reverse_lazy
from django.views import View
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)

from .models import Tarefas


class ListaTarefasView(ListView):
    model = Tarefas
    template_name = "listar_tarefas.html"
    context_object_name = "tarefas"
    paginate_by = 10

    def get_queryset(self):
        qs = Tarefas.objects.all()

        status = self.request.GET.get("status", "todas")

        if status == "pendentes":
            qs = qs.filter(concluido=False)

        elif status == "concluidas":
            qs = qs.filter(concluido=True)

        sort = self.request.GET.get("sort", "recentes")

        if sort == "titulo_asc":
            qs = qs.order_by("titulo", "-id")

        elif sort == "titulo_desc":
            qs = qs.order_by("-titulo", "-id")

        else:
            qs = qs.order_by("-criado_em", "-id")

        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        ctx["status"] = self.request.GET.get("status", "todas")
        ctx["sort"] = self.request.GET.get("sort", "recentes")

        ctx["pendentes_count"] = Tarefas.objects.filter(
            concluido=False
        ).count()

        ctx["concluidas_count"] = Tarefas.objects.filter(
            concluido=True
        ).count()

        return ctx


class CriarTarefa(CreateView):
    model = Tarefas
    fields = ["titulo"]
    template_name = "criar.html"
    success_url = reverse_lazy("core:lista_tarefas")


class DetalheTarefa(DetailView):
    model = Tarefas
    template_name = "detalhe.html"
    context_object_name = "tarefa"


class AtualizarTarefa(UpdateView):
    model = Tarefas
    fields = ["titulo"]
    template_name = "editar.html"
    success_url = reverse_lazy("core:lista_tarefas")


class DeletarTarefa(DeleteView):
    model = Tarefas
    template_name = "confirmar_delete.html"
    success_url = reverse_lazy("core:lista_tarefas")


class DeletarTodasTarefas(View):

    def post(self, request, *args, **kwargs):
        Tarefas.objects.all().delete()

        return redirect(
            reverse_lazy("core:lista_tarefas")
        )


class AlternarConclusaoTarefaView(View):

    def post(self, request, pk):

        tarefa = get_object_or_404(Tarefas, pk=pk)

        tarefa.concluido = not tarefa.concluido

        tarefa.save(update_fields=["concluido"])

        return redirect(
            self.get_redirect_url(request)
        )

    def get_redirect_url(self, request):

        status = request.POST.get(
            "status",
            "todas"
        )

        if status not in {
            "todas",
            "pendentes",
            "concluidas"
        }:
            status = "todas"

        sort = request.POST.get(
            "sort",
            "recentes"
        )

        if sort not in {
            "recentes",
            "titulo_asc",
            "titulo_desc"
        }:
            sort = "recentes"

        try:

            page = int(
                request.POST.get("page", 1)
            )

            if page < 1:
                page = 1

        except:
            page = 1

        url = reverse(
            "core:lista_tarefas"
        )

        return (
            f"{url}?"
            f"status={status}"
            f"&sort={sort}"
            f"&page={page}"
        )