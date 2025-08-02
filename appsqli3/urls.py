from django.urls import path
from . import views

app_name = 'appsqli3'

urlpatterns = [
    path('login/', views.vuln_sqli3_login, name='vuln_sqli3_login'),
    path('home/', views.vuln_sqli3_home, name='vuln_sqli3_home'),
]