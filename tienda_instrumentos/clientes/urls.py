from django.urls import path
from . import views

app_name = "clientes"

urlpatterns = [
    path('', views.lista_clientes, name='lista_clientes'),
    path('<int:pk>/', views.detalle_cliente, name='detalle_cliente'),
    path('crear/', views.crear_cliente, name='crear_cliente'),
    path("profile/", views.profile, name="profile"),
]