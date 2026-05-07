from django.urls import path

from . import views


urlpatterns = [

    path('', views.library_list),

    path('add/', views.add_book),

    path('edit/<int:pk>/', views.edit_book),

    path('delete/<int:pk>/', views.delete_book),

]