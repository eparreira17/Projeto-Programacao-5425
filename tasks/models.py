from django.contrib.auth.models import User
from django.db import models
from django.utils.timezone import now


class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    quantity = models.IntegerField(default=1)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Cao(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    nome = models.CharField(max_length=100)
    raca = models.CharField(max_length=200)
    idade = models.IntegerField(default=0)
    alergias = models.CharField(max_length=1, choices=[("S", "Sim"), ("N", "Não")], default="N")
    sexo = models.CharField(max_length=1, choices=[("M", "Macho"), ("F", "Fêmea")])
    info_add = models.CharField(blank=True, default="", null=True)

    def __str__(self):
        return self.nome


class Marcacao(models.Model):
    ESTADOS = [
        ("pendente", "Pendente"),
        ("confirmado", "Confirmado"),
        ("concluido", "Concluído"),
        ("cancelado", "Cancelado"),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    nome = models.CharField(max_length=100)
    data_inicio = (
        models.DateField()
    )  # https://docs.djangoproject.com/en/6.0/ref/models/fields/
    data_fim = models.DateField()
    cao = models.ForeignKey('Cao', on_delete=models.CASCADE, null=True, blank=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default="pendente")
    created_at = models.DateTimeField(auto_now_add=True)
    comida = models.CharField(max_length=1, choices=[("S", "Sim"), ("N", "Não")], default="S")
    info_add = models.CharField(blank=True, default="", null=True)

    def __str__(self):
        return self.nome

class Notificacao(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    mensagem = models.CharField(max_length=255)
    lida = models.BooleanField(default=False)
    criada = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.mensagem

class Contacto(models.Model):
    nome = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    mensagem = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    lido = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.nome} - {self.email}"
