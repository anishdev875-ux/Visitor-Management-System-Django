from django.urls import path
from . import views

urlpatterns = [

    path("register/", views.register, name="employee_register"),

    path("login/", views.employee_login, name="employee_login"),

    path("dashboard/", views.dashboard, name="dashboard"),

    path("logout/", views.employee_logout, name="employee_logout"),

]