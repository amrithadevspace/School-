from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'temp/home.html')

def principal(request):
    return render(request, 'temp/principal.html')

def teacher(request):
    return render(request, 'temp/teacher.html')

def student(request):
    return render(request, 'temp/student.html')

