from django.shortcuts import render
from notification.models import Notification
import datetime

# Create your views here.
def notification(request):
    if request.method=="POST":
        obj=Notification()
        obj.date=datetime.datetime.today()
        obj.time=datetime.datetime.now()
        obj.notification=request.POST.get('Message')
        obj.save()

    return render(request,'notification/post_notification.html')

def view_notification(request):
    obj=Notification.objects.all()
    context={
        "aa":obj
    }
    return render(request,'notification/view_notification.html',context)