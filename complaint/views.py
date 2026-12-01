from django.shortcuts import render
from complaint.models import Complaint
import datetime
# Create your views here

def complaint(request):
    ss=request.session['u_id']
    if request.method=="POST":
        obj=Complaint()
        obj.student_id=ss
        obj.complaint=request.POST.get('comp')
        obj.date=datetime.datetime.today()
        obj.reply='pending'
        obj.save()
    return render(request,'complaint/post_complaint.html')

def view_complaint(request):
    obj=Complaint.objects.all()
    context={
        "aa":obj
    }
    return render(request,'complaint/view_complaint.html',context)

def reply(request,idd):
    if request.method=='POST':
        obj=Complaint.objects.get(complaint_id=idd)
        obj.reply=request.POST.get('reply')
        obj.save()
    return render(request,'complaint/post_reply.html')

def view_reply(request):
    obj=Complaint.objects.all()
    context={
        "aa":obj
    }
    return render(request,'complaint/view_reply.html',context)
