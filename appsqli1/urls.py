from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

app_name = 'appsqli1'

urlpatterns = [
    path('vuln_login/', views.vuln_login, name='vuln_login'),
    path('home/', views.home, name='home'),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
