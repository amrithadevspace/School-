from django.shortcuts import render
from teacher.models import Teacher
from login.models import Login

# Create your views here.
def teacher(request):
    if request.method=="POST":
        obj=Teacher()
        obj.status="pending"
        obj.fist_name=request.POST.get('First_Name')
        obj.last_name=request.POST.get('Last_Name')
        obj.email_id=request.POST.get('Email_ID')
        obj.phone_no=request.POST.get('Phone_Number')
        obj.qualification=request.POST.get('Qualification')
        obj.subject=request.POST.get('Subject')
        obj.user_name=request.POST.get('username')
        obj.password=request.POST.get('password')
        obj.gender=request.POST.get('Gender')
        obj.save()

        k = Login()
        k.username = obj.user_name
        k.password = obj.password
        k.u_id = obj.teacher_id
        k.type = 'teacher'
        k.save()
    return render(request,'teacher/teacher_register.html')

def manage_teacher(request):
    obj=Teacher.objects.all()
    context={
        'aa':obj
    }
    return render(request,'teacher/manage_teacher.html',context)
def accept(request,idd):
    obj=Teacher.objects.get(teacher_id=idd)
    obj.status='accepted'
    obj.save()
    return manage_teacher(request)
def reject(request,idd):
    obj=Teacher.objects.get(teacher_id=idd)
    obj.status='rejected'
    obj.save()
    return manage_teacher(request)