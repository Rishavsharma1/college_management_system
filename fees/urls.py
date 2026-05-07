from django.urls import path
from . import views

urlpatterns = [

    path('', views.fee_list),

    path('add/', views.fee_add),

]