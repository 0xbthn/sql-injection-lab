from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate
from django.shortcuts import redirect
from django.core.exceptions import ObjectDoesNotExist
from django.db import connection
from django.contrib.auth.decorators import login_required
# Create your views here.
def vuln_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        
        with connection.cursor() as cursor:
            cursor.execute(f"SELECT * FROM auth_user WHERE username='{username}' AND password='{password}'")
            user_data = cursor.fetchone()
        
        if user_data:
            user = User.objects.using('appsqli1').get(id=user_data[0])
            login(request, user)
            return redirect('sqli1:home')
        else:
            return render(request, 'vuln_sqli1_login.html', {'error': 'Invalid username or password'})
    
    return render(request, 'vuln_sqli1_login.html')


@login_required
def home(request):
    return render(request, 'home_sqli1.html')
