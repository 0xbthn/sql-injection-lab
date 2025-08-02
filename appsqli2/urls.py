from django.urls import path
from . import views

app_name = 'appsqli2'

urlpatterns = [
    path('search/', views.vuln_user_search, name='vuln_user_search'),
]