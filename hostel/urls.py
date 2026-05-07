from django.urls import path

from . import views


urlpatterns = [

    path('', views.hostel_list),

    path('add/', views.add_hostel),

    path('edit/<int:pk>/', views.edit_hostel),

    path('delete/<int:pk>/', views.delete_hostel),

]