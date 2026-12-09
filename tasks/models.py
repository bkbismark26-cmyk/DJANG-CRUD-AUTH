from django.conf import settings
from django.db import models


class Task(models.Model):
    title = models.CharField("Título", max_length=100)
    description = models.TextField("Descripción", blank=True)
    created = models.DateTimeField("Creada", auto_now_add=True)
    datecompleted = models.DateTimeField("Completada", null=True, blank=True)
    important = models.BooleanField("Importante", default=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Usuario")

    class Meta:
        verbose_name = "tarea"
        verbose_name_plural = "tareas"

    def __str__(self):
        return self.title
