from django.urls import path, include
from .views.manage_students_view import ManageStudentCreateView,ManageStudent

urlpatterns = [
    path('create/', ManageStudentCreateView.as_view()),
    path('students/<int:pk>/', ManageStudent.as_view()),
]