from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect, get_object_or_404
from .models import Task, Cao, Marcacao, Notificacao, Contacto
from .forms import RegisterForm
from django.utils import timezone
from django.contrib.admin.views.decorators import staff_member_required

@login_required
def task_list(request):
    tasks = Task.objects.all()
    search = request.GET.get("search")
    if search:
        tasks = tasks.filter(title__icontains=search)
    min_q = request.GET.get("min_q")
    max_q = request.GET.get("max_q")
    if min_q:
        tasks = tasks.filter(quantity__gte=min_q)
    if max_q:
        tasks = tasks.filter(quantity__lte=max_q)
    start_date = request.GET.get("start_date")
    end_date = request.GET.get("end_date")
    if start_date:
        tasks = tasks.filter(created_at__date__gte=start_date)
    if end_date:
        tasks = tasks.filter(created_at__date__lte=end_date)
    status = request.GET.get("status")
    if status == "done":
        tasks = tasks.filter(completed=True)
    elif status == "todo":
        tasks = tasks.filter(completed=False)
    sort = request.GET.get("sort", "-created_at")
    if sort not in [
        "title",
        "-title",
        "created_at",
        "-created_at",
        "quantity",
        "-quantity",
    ]:
        sort = "-created_at"
    tasks = tasks.order_by(sort)
    return render(request, "tasks/dashboard.html", {"tasks": tasks})

@login_required
def task_create(request):
    if request.method == "POST":
        title = request.POST.get("title")
        quantity = request.POST.get("quantity")
        if title:
            Task.objects.create(title=title)
            quantity = quantity or 1
            return redirect("task_list")
    return render(request, "tasks/task_form.html")

@login_required
def toggle_task(request, id):
    task = get_object_or_404(Task, id=id)
    task.completed = not task.completed
    task.save()
    return redirect("task_list")

@login_required
def task_update(request, id):
    task = get_object_or_404(Task, id=id)
    if request.method == "POST":
        task.title = request.POST.get("title")
        task.quantity = request.POST.get("quantity") or 1
        task.save()
        return redirect("task_list")
    return render(request, "tasks/task_form.html", {"task": task})

@login_required
def apagar_tarefa(request, id):
    task = get_object_or_404(Task, id=id)
    if request.method == "POST":
        task.delete()
        return redirect("task_list")
    return render(request, "tasks/task_delete.html", {"task": task})

def custom_logout(request):
    logout(request)
    return redirect("login")

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegisterForm()
    return render(request, "tasks/criar_conta.html", {"form": form})

def hero(request):
    return render(request, "tasks/hero.html")

@login_required
def adicionar_cao(request):
    if request.method == "POST":
        nome = request.POST.get("nome")
        raca = request.POST.get("raca")
        idade = request.POST.get("idade")
        sexo = request.POST.get("sexo")
        alergias = request.POST.get("alergias")
        info_add = request.POST.get("info_add")
        Cao.objects.create(user=request.user, nome=nome, raca=raca, idade=idade, sexo=sexo, alergias=alergias, info_add=info_add)
        return redirect("dashboard")
    return render(request, "tasks/editar_cao.html", {"cao": None})

@login_required
def editar_cao(request, id):
    cao = get_object_or_404(Cao, id=id, user=request.user)if id else None
    if request.method == "POST":
        nome = request.POST.get("nome")
        raca = request.POST.get("raca")
        idade = request.POST.get("idade")
        alergias = request.POST.get("alergias")
        sexo = request.POST.get("sexo")
        info_add = request.POST.get("info_add")
        if cao:
            cao.nome = nome
            cao.raca = raca
            cao.idade = idade
            cao.alergias = alergias
            cao.sexo = sexo
            cao.info_add = info_add
            cao.save()
        else:
            Cao.objects.create(
                user=request.user,
                nome=nome,
                raca=raca,
                idade=idade,
                alergias=alergias,
                sexo=sexo,
                info_add=info_add,
            )
        return redirect("dashboard")
    return render(request, "tasks/editar_cao.html", {"cao": cao})


@login_required
def dashboard(request):
    caes = Cao.objects.filter(user=request.user)
    marcacoes = Marcacao.objects.filter(user=request.user).order_by("data_inicio")
    marcacoes_ativas = marcacoes.exclude(estado__in=["concluido", "cancelado"])
    total = marcacoes.count()
    concluidas = marcacoes.filter(estado="concluido").count()
    proxima = (
        marcacoes.filter(data_inicio__gte=timezone.now().date())
        .exclude(estado="concluido")
        .first()
    )  # https://www.w3schools.com/django/ref_lookups_gte.php
    notificacoes = Notificacao.objects.filter(user=request.user, lida=False).order_by('-criada')
    return render(
        request,
        "tasks/dashboard.html",
        {
            "caes": caes,
            "marcacoes": marcacoes,
            "marcacoes_ativas": marcacoes_ativas,
            "total": total,
            "concluidas": concluidas,
            "proxima": proxima,
            "notificacoes": notificacoes,
        },
    )

@login_required
def nova_marcacao(request):
    caes = Cao.objects.filter(user=request.user)
    if request.method == "POST":
        id_cao = request.POST.get("cao")
        cao = get_object_or_404(Cao, id=id_cao, user=request.user)
        data_inicio = request.POST.get("data_inicio")
        data_fim = request.POST.get("data_fim")
        comida = request.POST.get("comida")
        info_add = request.POST.get("info_add")
        if data_inicio and data_fim:
            Marcacao.objects.create(
                user=request.user,
                nome=cao.nome,
                cao=cao,
                data_inicio=data_inicio,
                data_fim=data_fim,
                comida=comida,
                info_add=info_add,
            )
            Notificacao.objects.create(user=request.user, mensagem=f"Nova marcação criada para {data_inicio}.")
        return redirect("dashboard")
    return render(request, "tasks/nova_marcacao.html", {"caes": caes})

@login_required
def editar_marcacao(request, id):
    marcacao = get_object_or_404(Marcacao, id=id, user=request.user)
    if request.method == "POST":
        marcacao.data_inicio = request.POST.get("data_inicio")
        marcacao.data_fim = request.POST.get("data_fim")
        marcacao.comida = request.POST.get("comida")
        marcacao.info_add = request.POST.get("info_add")
        marcacao.save()
        return redirect("dashboard")
    return render(request, "tasks/editar_marcacao.html", {"marcacao": marcacao})

@login_required
def apagar_marcacao(request, id):
    marcacao = get_object_or_404(Marcacao, id=id, user=request.user)
    marcacao.delete()
    return redirect("dashboard")

@login_required
def apagar_cao(request, id):
    cao = get_object_or_404(Cao, id=id, user=request.user)
    cao.delete()
    return redirect("dashboard")

@login_required
def apagar_notificacao(request, id):
    noti = get_object_or_404(Notificacao, id=id, user=request.user)
    noti.delete()
    return redirect("dashboard")

@login_required
def historico(request):
    marcacoes = Marcacao.objects.filter(user=request.user).order_by('-data_inicio')
    return render(request, "tasks/historico.html", {"marcacoes": marcacoes})

@staff_member_required
def admin_marcacoes(request):
    marcacoes = Marcacao.objects.all().order_by('-created_at')
    return render(request, "tasks/admin_marcacoes.html", {"marcacoes": marcacoes})

@staff_member_required
def atualizar_estado(request, id):
    marcacao = get_object_or_404(Marcacao, id=id)
    if request.method == "POST":
        estado = request.POST.get("estado")
        marcacao.estado = estado
        marcacao.save()
        Notificacao.objects.create(
            user=marcacao.user,
            mensagem=f"A sua marcação de {marcacao.data_inicio} foi {estado}."
        )
    return redirect("admin_marcacoes")

def contacto(request):
    if request.method == "POST":
        mensagem = request.POST.get("mensagem")
        Contacto.objects.create(mensagem=mensagem)
        return redirect("dashboard")
    return render(request, "tasks/contacto.html")
