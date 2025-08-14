from django.shortcuts import render,redirect
from django.http import HttpResponse
from store.models import userdata,pic
from store.models import basedata
import os

# Create your views here.
def test(request):
    return HttpResponse("this is my first server")

def home(request):
    return HttpResponse("this  my first server")

def web(request):
    return render(request,'web.html')

def practise(request):
    return render(request,'practise.html')

def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')

def contact(request):
    return render(request,'contact.html')

def add(request):
    return render(request,'add.html')

def addcode(request):
    a=int(request.GET['a1'])
    b=int(request.GET['a2'])
    c=a+b
    return HttpResponse(c)

def max(request):
    return render(request,'max.html')

def addcode1(request):
    a=int(request.GET['a3'])
    b=int(request.GET['a4'])
    if(a>b):
        return HttpResponse("a is the max no")
    elif(b>a):
        return HttpResponse("b is the max no")
    else:
        return HttpResponse("Both no are same")
    
def evenodd(request):
    return render(request,'evenodd.html')

def addcode2(request):
    a=int(request.GET['a5'])
    if(a%2==0):
        return HttpResponse("The no is even")
    else:
        return HttpResponse("The no is odd no")
    
def factorial(request):
    return render(request,'factorial.html')

def addcode3(request):
    a=int(request.GET['a6'])
    fact = 1
    while(a!=0):
        fact = fact * a
        a = a - 1
    return HttpResponse(f"Factorial is: {fact}")

def Signup(request):
    return render(request,'signup.html')

def sign(request):
    u=userdata()
    u.Name=request.GET['c1']
    u.Email=request.GET['c2']
    u.Contact=request.GET['c3']
    u.Gender=request.GET['Gender']
    u.Password=request.GET['c4']
    u.save()
    return render(request,'signup.html')

def studentdata(request):
    return render(request,'studentdata.html')

def Student(request):
    s=basedata()
    s.Name=request.GET['d1']
    s.GurdianName=request.GET['d2']
    s.RollNo=request.GET['d3']
    s.Section=request.GET['d4']
    s.Address=request.GET['d5']
    s.Contact=request.GET['d6']
    s.Email=request.GET['d7']
    s.Gender=request.GET['Gender']
    s.Country=request.GET['d8']
    s.save()
    return render(request,'studentdata.html')

def login(request):
    return render(request,'login.html')

def log(request):
    a=request.GET['Email']
    b=request.GET['Password']
    if userdata.objects.filter(Email=a,Password=b):
        return render(request,'practise.html')
    else:
        return render(request,'login.html')

def logout(request):
    return render(request,'logout.html')

def show(request):
    a=userdata.objects.all()
    return render(request,'show.html',{'x':a})#json format

def dele(request,id):
    d=userdata.objects.get(id=id)
    d.delete()
    return render(request,'show.html')

def edit(request,id):
    e=userdata.objects.get(id=id)
    return render(request,'edit.html',{'x':e})#json format

def edcode(request,id):
    d=userdata.objects.get(id=id)
    d.Name=request.GET['c1']
    d.Email=request.GET['c2']
    d.Contact=request.GET['c3']
    d.Gender=request.GET['Gender']
    d.Password=request.GET['c4']
    d.save()
    return render(request,'show.html')

def handle_upd(file,filename):
    if not os.path.exists('store/static/upload/'):
        os.mkdir('store/static/upload/')
    with open('store/static/upload/'+filename,'wb+') as dest:
        for c in file.chunks():
            dest.write(c)

def upd(request):
    if request.method=='POST':
        handle_upd(request.FILES['e2'],str(request.FILES['e2']))
        url = "upload/"+str(request.FILES['e2'])
        u = pic()
        u.name = request.POST['e1']
        u.url = url
        u.save()
        return redirect("../upload")
    
def upload(request):
    return render(request,'upload.html')