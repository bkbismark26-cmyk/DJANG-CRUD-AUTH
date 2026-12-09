from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from django.views.generic import TemplateView

from . import views
from .forms import SigninForm

urlpatterns = [
    path("", TemplateView.as_view(template_name="tasks/home.html"), name="home"),
    path("signup/", views.signup, name="signup"),
    path("signin/", LoginView.as_view(
        template_name="tasks/auth.html", authentication_form=SigninForm,
        extra_context={"heading": "Iniciar sesión"}, redirect_authenticated_user=True,
    ), name="signin"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("tasks/", views.task_list, name="tasks"),
    path("tasks_completed/", views.task_list, {"completed": True}, name="completed_tasks"),
    path("tasks/create/", views.create_task, name="create_task"),
    path("tasks/<int:pk>/", views.task_detail, name="task_detail"),
    path("tasks/<int:pk>/complete/", views.complete_task, name="complete_task"),
    path("tasks/<int:pk>/delete/", views.delete_task, name="delete_task"),
]
