from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", views.login, name="login"),
    path("logout/", views.logout, name="logout"),
    path("contract/", views.contract_list, name="contract_list"),
    path("contract/<int:contract_id>/", views.contract_detail, name="contract_detail"),
]
