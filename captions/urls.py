from django.urls import path
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('', views.home, name='home'),
    path('history/', views.history, name='history'),
    path('delete/<int:caption_id>/', views.delete_caption, name='delete_caption'),
    path('export-csv/', views.export_captions_csv, name='export_captions_csv'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('register/', views.register, name='register'), 
    path(
    'login/',
    auth_views.LoginView.as_view(
        template_name='captions/login.html',
        next_page='home'
    ),
    name='login'
),
   path(
    'logout/',
    auth_views.LogoutView.as_view(next_page='home'),
    name='logout'
),
]