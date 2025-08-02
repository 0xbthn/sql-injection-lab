from django.shortcuts import render
from django.http import HttpResponse
from .models import Users, Secret3Flag

# Create your views here.
def vuln_sqli3_login(request):
    username = request.GET.get('username', '')
    password = request.GET.get('password', '')

    users_list = Users.objects.using('appsqli3').all()


    login_success = False
    error_message = None

    if username and password:
        raw_query = f"""
            SELECT * FROM appsqli3_users
            WHERE username = '{username}'
            AND password = '{password}'
            LIMIT 1
        """
        try:
            users = Users.objects.using('appsqli3').raw(raw_query)
            for _ in users:
                login_success = True
                break
        except Exception as e:
            error_message = str(e)
            return render(request, 'vuln_sqli3_login.html', {'message': f"Database Error: {error_message}", 'users_list': users_list})

    if login_success:
        flag = Secret3Flag.objects.using('appsqli3').first()
        return render(request, 'home_sqli3.html', {'message': 'Login successful!', 'users_list': users_list, 'flag': flag})
    else:
        return render(request, 'vuln_sqli3_login.html', {'message': 'Invalid username or password.', 'users_list': users_list})

    
def vuln_sqli3_home(request):
    return render(request, 'home_sqli3.html')