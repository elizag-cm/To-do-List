from django.db import models


class Tarefas(models.Model):
    titulo = models.CharField(max_length=200)
    concluido = models.BooleanField(default=False)
    criado_em = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em", "-id"]

    def __str__(self):
        return self.titulo
