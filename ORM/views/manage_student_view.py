from django.http import HttpResponse
from django.views import View
from ORM.models.manage_student_model import Student


def student_list(request):

    students = Student.objects.all()
    for std in students:
        print(f" name = {std.name} | email = {std.email} | age = {std.age}")
    print(f"Total students are : {students.count() }")
          
    return HttpResponse("gsdgdf")


def student_create(request):

    for i in range(1, 21):
        Student.objects.create(
            name=f"Student {i}",
            email=f"student{i}@gmail.com",
            age=18 + i % 5
        )
    students = Student.objects.all()
    print(students.count() ,"Students are created.")
    return HttpResponse("gsdgdf")


def student_delete(request):
    students = Student.objects.all()
    print(students.count() ,"Students presents.")
    students.delete()
    print(" now ", students.count(), " is present.")
    return HttpResponse("gsdgdf")