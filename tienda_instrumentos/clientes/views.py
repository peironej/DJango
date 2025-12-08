from django.shortcuts import render, get_object_or_404, redirect
from .models import Cliente
from django.forms import ModelForm
from django.contrib.auth.decorators import login_required

class ClienteForm(ModelForm):
    class Meta:
        model = Cliente
        fields = ["nombre", "apellido", "email", "avatar"]

@login_required
def profile(request):
    cliente = request.user.cliente

    if request.method == "POST":
        form = ClienteForm(request.POST, request.FILES, instance=cliente)
        if form.is_valid():
            form.save()
            return redirect("clientes:profile")
    else:
        form = ClienteForm(instance=cliente)

    return render(request, "clientes/profile.html", {"form": form, "cliente": cliente})

def lista_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, "clientes/lista.html", {"clientes": clientes})

def detalle_cliente(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    return render(request, "clientes/detalle.html", {"cliente": cliente})

def crear_cliente(request):
    if request.method == "POST":
        form = ClienteForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("lista_clientes")
    else:
        form = ClienteForm()

    return render(request, "clientes/form.html", {"form": form})