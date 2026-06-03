from django.urls import path
from .import views
from django.contrib.auth import views as auth_views
from members.views import dashboard_view,register_view,landing_view
urlpatterns = [
    path('', views.landing_view, name='landing'),
    path('members',views.member_list,name='member_list'),
    path('profile/',views.profille_view,name='profile'),
    # ── Auth ──
    path('auth/login/',    auth_views.LoginView.as_view(template_name='registration/login.html'),  name='login'),
    path('logout/',   auth_views.LogoutView.as_view(), name='logout'),
    path('register/', register_view, name='register'),
     # ── Dashboard ──
    path('dashboard/', views.dashboard_view, name='dashboard'),
]
