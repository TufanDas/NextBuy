from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views import View
from ..models import Student, Class

# Create your views here.
class ManageStudentCreateView(View):
    def get(self, request):
        students = Student.objects.all()
        classes = Class.objects.all()
        print(students)
        context = {
            'students':students,
            'classes':classes,
        }
        return render(request, 'students/manage_all_students.html', context)
    
    def post(self, request, ):
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        date_of_birth = request.POST.get("date_of_birth")
        gender = request.POST.get("gender")
        student_class_id = request.POST.get("student_class")# id
        student_class = Class.objects.get(id=student_class_id)
        phone_number = request.POST.get("phone_number")
        email = request.POST.get("email")
        guardian_name = request.POST.get("guardian_name")
        guardian_contact = request.POST.get("guardian_contact")

        print("12 rows are inserted of Class Model.")
        student = Student(first_name=first_name, 
                       last_name=last_name, 
                       date_of_birth=date_of_birth, 
                       gender=gender, 
                       student_class=student_class, 
                       phone_number=phone_number, 
                       email=email, 
                       guardian_name=guardian_name, 
                       guardian_contact=guardian_contact
                       )
        student.save()   
        print("Student Creaate successfull")
        # return redirect('create')
        return HttpResponse("student create is success full.")

class ManageStudent(View):
    def get(self, request, pk):
       students = Student.objects.get(id=pk)
       print(students)
       context = {
            'students':students,
        }
       return render(request, 'students/manage_all_students.html', context)