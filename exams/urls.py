from django.urls import path
from . import views

urlpatterns = [

    path('', views.exam_list),

    path('add/', views.exam_create),

]