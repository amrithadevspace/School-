from django.shortcuts import render
from notes.models import Notes
from django.core.files.storage import FileSystemStorage
import datetime

# Create your views here.
def notes(request):
    ss=request.session['u_id']
    if request.method=="POST":
        obj=Notes()
        obj.teacher_id=ss
        obj.date=datetime.datetime.today()
        obj.time=datetime.datetime.now()
        # obj=request.POST.get('note')
        myfile=request.FILES['note']
        fs=FileSystemStorage()
        filename=fs.save(myfile.name,myfile)
        obj.note=myfile.name
        obj.save()
    return render(request,'notes/post_notes.html')

def view_notes(request):
    obj=Notes.objects.all()
    context={
        'aa':obj
    }
    return render(request,'notes/view_notes.html',context)
