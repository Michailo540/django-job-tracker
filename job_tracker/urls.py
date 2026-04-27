from django.urls import path
from . import views

urlpatterns = [

    # HOME
    path("", views.home, name="home"),

    # JOBS LIST (ОЦЕ ВАЖЛИВО ДЛЯ /jobs/)
    path("jobs/", views.job_list, name="job_list"),

    path("jobs/<int:pk>/", views.job_detail, name="job_detail"),

    path("jobs/create/", views.job_create, name="job_create"),

    path("jobs/<int:pk>/edit/", views.job_edit, name="job_edit"),

    path("jobs/<int:pk>/delete/", views.job_delete, name="job_delete"),

    path("dashboard/", views.dashboard, name="dashboard"),

    path("register/", views.register, name="register"),
]