

# Create your views here.
from django.http import HttpResponse
from django.shortcuts import render
from .models import Moviedata
from .models import User


def moviesapp_home(request):
    return HttpResponse('Movies APP Home')

def ram(request):
    return render(request, 'index.html')

def getmoviedata(request):
    movie = Moviedata.objects.all()
    return render(request, 'getmoviedata.html', {'movie': movie })

def add(request):
    c=0
    if request.method == 'POST':
        a= float(request.POST.get('num1'))
        b= float(request.POST.get('num2'))
        c= a+b

    return render(request, 'add.html', {'result': c})  

def signup(request):

        if request.method == 'POST':
            formname = request.POST.get('username')
            formemail = request.POST.get('email')
            formpassword = request.POST.get('password')
            formmobileno = request.POST.get('phone')

            xyz = User(name=formname, email=formemail, password=formpassword, mobileno=formmobileno)
            xyz.save()

        return render(request, 'signup.html') 


def signin(request):
    if request.method == 'POST':
        formname = request.POST.get('username')
        formpassword = request.POST.get('password')
        try:
            user = User.objects.get(name=formname, password=formpassword)
            # return HttpResponse('Signin Successful')
            return render(request, 'dashboard.html')
        except User.DoesNotExist:
            return HttpResponse('Invalid credentials. Please try again.')
    return render(request, 'signin.html')
