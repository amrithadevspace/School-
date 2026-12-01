from django.shortcuts import render
from student.models import Student
from login.models import Login

# Create your views here.
def student(request):
    if request.method=="POST":
        obj=Student()
        obj.status="pending"
        obj.student_name=request.POST.get('Student Name')
        obj.addmission_no=request.POST.get('Admission Number')
        obj.date_of_birth=request.POST.get('Date Of Birth')
        obj.adress=request.POST.get('address')
        obj.guardian=request.POST.get('Guardian')
        obj.phone_no=request.POST.get('Phone Number')
        obj.email_id=request.POST.get('Email ID')
        obj.date_of_addmission=request.POST.get('Date Of Admission')
        obj.username = request.POST.get('Username')
        obj.password = request.POST.get('Password')
        obj.gender=request.POST.get('Gender')
        obj.save()

        k=Login()
        k.username=obj.username
        k.password=obj.password
        k.u_id=obj.student_id
        k.type='student'
        k.save()
    return render(request,'student/student_register.html')

def manage_student(request):
    obj=Student.objects.all()
    context={
        "aa":obj
    }
    return render(request,'student/manage_student.html',context)
def accept(request,idd):
    obj=Student.objects.get(student_id=idd)
    obj.status='Accepted'
    obj.save()
    return manage_student(request)
def reject(request,idd):
    obj=Student.objects.get(student_id=idd)
    obj.status='Rejected'
    obj.save()
    return manage_student(request)
def update(request,idd):
    obj=Student.objects.get(student_id=idd)
    context={
        "k":obj
    }
    if request.method=='POST':
        obj=Student.objects.get(student_id=idd)
        obj.status='pending'
        obj.student_name = request.POST.get('Student Name')
        obj.addmission_no = request.POST.get('Admission Number')
        obj.date_of_birth = request.POST.get('Date Of Birth')
        obj.adress = request.POST.get('address')
        obj.guardian = request.POST.get('Guardian')
        obj.phone_no = request.POST.get('Phone Number')
        obj.email_id = request.POST.get('Email ID')
        obj.date_of_addmission = request.POST.get('Date Of Admission')
        obj.username = request.POST.get('Username')
        obj.password = request.POST.get('Password')
        obj.gender = request.POST.get('Gender')
        obj.save()
    return render(request,'student/update.html',context)
def view_update (request):
    obj=Student.objects.all()
    context={
        "aa":obj
    }
    return render(request, 'student/view_update.html', context)