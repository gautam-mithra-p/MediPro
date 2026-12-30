from django.shortcuts import render,redirect
from .models import usersinfo,doctorsinfo
from admin_app.views import *
# Create your views here.

def user_register(request):
    if request.method=="POST":
        photo=request.FILES.get('photo')
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        password=request.POST.get('password')
        data=usersinfo(photo=photo,name=name,email=email,phone=phone,password=password)
        data.save()
    return render(request,'signup.html')

def user_login(request):
    if request.method=="POST":
        useremail=request.POST.get('email')
        userpassword=request.POST.get('password')

        if useremail=="admin@gmail.com" and userpassword=="admin":
            request.session['email']=useremail
            request.session['admin']='admin'
            return render(request,'index.html')

        elif usersinfo.objects.filter(email=useremail, password=userpassword).exists():
            userdetails=usersinfo.objects.get(
                email=useremail,
                password=userpassword
            )

            request.session['uid']=userdetails.id
            request.session['uname']=userdetails.name
            request.session['uemail']=userdetails.email
            request.session['user']='user'
            return render(request,'index.html')

    return render(request,'login.html')


def logout(request):
    session_keys=list(request.session.keys())
    for key in session_keys:
        del request.session[key]
    return redirect(index)

def userprofile(request):
    userid=request.session['uid']
    data=usersinfo.objects.get(pk=userid)
    return render(request,'userprofile.html',{'result':data})

def userupdate(request,id):
    data=usersinfo.objects.get(pk=id)
    return render(request,'userupdate.html',{'result':data})

def userupdates(request,id):
    if request.method=="POST":
        userphoto=request.FILES.get('photo')
        username=request.POST.get('name')
        useremail=request.POST.get('email')
        userphone=request.POST.get('phone')
        userpassword=request.POST.get('password')
        data=usersinfo(id=id,photo=userphoto,name=username,email=useremail,phone=userphone,password=userpassword)
        data.save()
        return redirect(userview)
    return render(request,'userupdate.html')

def doctor_register(request):
    if request.method=="POST":
        docphoto=request.FILES.get('photo')
        docname=request.POST.get('name')
        docspecialization=request.POST.get('specialization')
        docpayment=request.POST.get('payment')
        doctiming=request.POST.get('timing')
        data=doctorsinfo(docphoto=docphoto,docname=docname,docspecialization=docspecialization,docpayment=docpayment,doctiming=doctiming)
        data.save()
    return render(request,'doctorregistration.html')

def doctorupdate(request,id):
    data=doctorsinfo.objects.get(pk=id)
    return render(request,'doctorupdate.html',{'result':data})

def doctorupdates(request,id):
    if request.method=="POST":
        docphoto=request.FILES.get('photo')
        docname=request.POST.get('name')
        docspecialization=request.POST.get('specialization')
        docpayment=request.POST.get('payment')
        doctiming=request.POST.get('timing')
        data=doctorsinfo(id=id,docphoto=docphoto,docname=docname,docspecialization=docspecialization,docpayment=docpayment,doctiming=doctiming)
        data.save()
        return redirect(doctorview)
    return render(request,'doctorupdate.html')

def bookapp(request):
    userid=request.session['uid']
    docdet=doctorsinfo.objects.all()
    if request.method=="POST":
        patientname=request.POST.get("patientname")
        patientage=request.POST.get("patientage")
        patientemail=request.POST.get("patientemail")
        patientphone=request.POST.get("patientphone")
        docname=request.POST.get("docname")
        bookingdate=request.POST.get("bookingdate")
        patientproblem=request.POST.get("patientproblem")
        data=appointment_details(userid=userid,patientname=patientname,patientage=patientage,patientemail=patientemail,patientphone=patientphone,docname=docname,bookingdate=bookingdate,patientproblem=patientproblem)
        data.save()
    return render(request,'appointment.html',{'result':docdet})