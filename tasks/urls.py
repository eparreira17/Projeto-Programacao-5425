from django.urls import path
from . import views

urlpatterns = [
    path("", views.hero, name="hero"),
    path("dashboard", views.dashboard, name="dashboard"),
    path("nova/", views.task_create, name="task_create"),
    path("toggle/<int:id>/", views.toggle_task, name="toggle_task"),
    path("editar/<int:id>/", views.task_update, name="task_update"),
    path("apagar/<int:id>/", views.apagar_tarefa, name="apagar_tarefa"),
    path("logout/", views.custom_logout, name="logout"),
    path("criar_conta/", views.register, name="criar_conta"),
    path("adicionar_cao/", views.adicionar_cao, name="adicionar_cao"),
    path("editar_cao/<int:id>/", views.editar_cao, name="editar_cao_edit"),
    path("apagar_cao/<int:id>/", views.apagar_cao, name="apagar_cao"),
    path("nova_marcacao/", views.nova_marcacao, name="nova_marcacao"),
    path("editar_marcacao/<int:id>/", views.editar_marcacao, name="editar_marcacao"),
    path("apagar_marcacao/<int:id>/", views.apagar_marcacao, name="apagar_marcacao"),
    path("apagar_notificacao/<int:id>/", views.apagar_notificacao, name="apagar_notificacao"),
    path("historico/", views.historico, name="historico"),
    path("admin_marcacoes/", views.admin_marcacoes, name="admin_marcacoes"),
    path("atualizar_estado/<int:id>/", views.atualizar_estado, name="atualizar_estado"),
    path("contacto/", views.contacto, name="contacto"),
]
