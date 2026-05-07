from django.urls import path
from . import views

urlpatterns = [

    path('', views.notice_list),

    path('add/', views.notice_add),

    path('edit/<int:pk>/', views.notice_edit),

    path('delete/<int:pk>/', views.notice_delete),

]