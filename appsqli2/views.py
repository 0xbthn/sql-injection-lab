from django.shortcuts import render
from .models import Users

# Create your views here.
def vuln_user_search(request):
    try:
        username = request.GET.get('username', '')
        users = Users.objects.using('appsqli2').raw(f"SELECT * FROM appsqli2_users WHERE username = '{username}'")
        output = [u.username for u in users]
        return render(request, 'vuln_sqli2_search.html', {'output': output})
    except Exception:
        # Do not display anything on error
        return render(request, 'vuln_sqli2_search.html', {})
