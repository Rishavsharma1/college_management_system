from django.urls import path

from . import views


urlpatterns = [

    path('', views.student_list),

    path('add/', views.add_student),

    path('edit/<int:pk>/', views.edit_student),

    path('delete/<int:pk>/', views.delete_student),

    path('export/pdf/', views.export_students_pdf),

]