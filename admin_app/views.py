from django.shortcuts import render,redirect
from user_app.models import *

# Create your views here.


def home(request):
    return render(request,'index.html')

def index(request):
    return render(request,'index.html')

def userview(request):
    data=usersinfo.objects.all()

    return render(request,'userview.html',{'users':data})

def userdelete(request,id):
    data=usersinfo.objects.get(pk=id)
    data.delete()
    return redirect(userview)

def doctorview(request):
    data=doctorsinfo.objects.all()
    return render(request,'doctorsview.html',{'doctordata':data})

def doctordelete(request,id):
    data=doctorsinfo.objects.get(pk=id)
    data.delete()
    return redirect(doctorview)