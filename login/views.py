from django.shortcuts import render
from login.models import  Login
from django.http import HttpResponseRedirect

# Create your views here.

def login(request):
    if request.method=="POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        obj=Login.objects.filter(username=username,password=password)
        tp=""
        for ob in obj:
            tp= ob.type
            uid = ob.u_id
            if tp == "principal":
                request.session["u_id"]=uid
                return HttpResponseRedirect('/temp/princi/')
            elif tp == "teacher":
                request.session["u_id"] = uid
                return HttpResponseRedirect('/temp/teach/')
            elif tp == "student":
                request.session["u_id"]=uid
                return HttpResponseRedirect('/temp/stud/')
        else:
            msg= "username.pass word incorrect......please try again......"
            context ={
                    'msg':msg
                }
            return render(request, 'login/login.html', context)
    return render(request,'login/login.html')


