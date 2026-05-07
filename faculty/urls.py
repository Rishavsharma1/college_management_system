from django.urls import path
from . import views

urlpatterns = [

    path('', views.faculty_list),

    path('add/', views.faculty_add),

    path('edit/<int:pk>/', views.faculty_edit),

    path('delete/<int:pk>/', views.faculty_delete),

]