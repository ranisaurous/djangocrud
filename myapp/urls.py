from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add/', views.student, name='add'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('update/<int:id>', views.update_student, name='update'),
]