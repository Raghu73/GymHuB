from django.urls import path
from . import views

urlpatterns = [
    path('',      views.session_list,name='session_list'),
    path('<int:pk>/',views.session_detail, name='session_detail'),
    path('create/',   views.session_create, name='session_create'),
    path('<int:pk>/edit/', views.session_edit, name='session_edit'),
    path('<int:pk>/delete/', views.session_delete, name='session_delete'),
    path('<int:session_pk>/add-exercise/', views.add_exercise_log,name='add_exercise_log'),
    path('log/<int:log_pk>/add-set/',  views.add_set_log,name='add_set_log'),



]