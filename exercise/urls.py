from django. urls import path
from . import views
from exercise.views import exercise_delete,exercise_list,exercise_edit,exercise_create,exercise_detail

urlpatterns = [
    path('',  views.exercise_list,   name='exercise_list'),
    path('<int:pk>/',views.exercise_detail, name='exercise_detail'),
    path('add/',views.exercise_create, name='exercise_create'),
    path('<int:pk>/edit/', views.exercise_edit,   name='exercise_edit'),
    path('<int:pk>/delete/',views.exercise_delete, name='exercise_delete'),
]