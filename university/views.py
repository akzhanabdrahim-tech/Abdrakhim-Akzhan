from django.shortcuts import render, get_object_or_404
from .models import Course, Student, Professor

def course_list(request):
    semester = request.GET.get('semester')
    courses = Course.objects.all()
    if semester:
        courses = courses.filter(semester=semester)
    return render(request, 'university/course_list.html', {'courses': courses})

def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    return render(request, 'university/course_detail.html', {'course': course})

def student_list(request):
    students = Student.objects.all()
    return render(request, 'university/student_list.html', {'students': students})

def student_detail(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    return render(request, 'university/student_detail.html', {'student': student})

def professor_courses(request, professor_id):
    professor = get_object_or_404(Professor, id=professor_id)
    courses = Course.objects.filter(professor=professor)
    return render(request, 'university/professor_courses.html', {
        'professor': professor,
        'courses': courses
    })
