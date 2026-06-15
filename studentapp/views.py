from django.shortcuts import render
from .models import Student

def student_list(request):
    students = Student.objects.all()

    context = {
        'students': students,
        'total_students': students.count()
    }

    return render(request, 'studentapp/student_list.html', context)