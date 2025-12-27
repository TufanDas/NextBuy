
from django.urls import path
from . import views

urlpatterns = [
    path('student-list', views.student_list, name="student_list"),
    path('student-create', views.student_create, name="student_create"),
    path('student-delete', views.student_delete, name="student_delete"),
]