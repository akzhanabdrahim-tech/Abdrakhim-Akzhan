from django.db import models

class Professor(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Course(models.Model):
    title = models.CharField(max_length=150)
    code = models.CharField(max_length=10, unique=True)

    professor = models.ForeignKey(Professor, on_delete=models.CASCADE)
    credits = models.IntegerField()
    semester = models.CharField(max_length=10, choices=[('Spring', 'Spring'), ('Fall', 'Fall')])

    def __str__(self):
        return self.title

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    enrollment_year = models.IntegerField()
    major = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    grade = models.CharField(max_length=2, null=True, blank=True)

    class Meta:

        unique_together = ('student', 'course')


