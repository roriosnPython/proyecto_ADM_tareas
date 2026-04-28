from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout

def login_view(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('dashboard')  # 🔥 CLAVE
        else:
            return render(request, 'users/login.html', {
                'error': 'Credenciales inválidas'
            })

    return render(request, 'users/login.html')

from django.contrib.auth.decorators import login_required

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')