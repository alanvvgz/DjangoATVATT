from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import Conta

def home(request):
    if request.method == 'GET':
        return render(request, 'cadastro.html')

    elif request.method == 'POST':
        email = request.POST.get('email')
        senha = request.POST.get('senha')
        
        user = Conta(email=email, senha=senha)
        user.save()

        return redirect('login')

def login(request):
    if request.method == 'GET':
        return render(request, 'login.html')

    elif request.method == 'POST':
        email = request.POST.get('email')
        senha = request.POST.get('senha')

        user = Conta.objects.filter(email=email, senha=senha).first()

        if user:
            return HttpResponse(f'Você logou')
        else:
            return HttpResponse('Usuário ou senha erradas')