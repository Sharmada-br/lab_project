from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('students/', views.get_students),
    path('create-student/', views.create_student),
    path('update-student/<int:id>/', views.patch_student),
    path('delete-student/<int:id>/', views.delete_student),
    path('student-view/', views.students),
    path('api/students/', views.student_list),
]