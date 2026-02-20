from django.core.mail import send_mail
from django.http import HttpResponse
from django.conf import settings
from django.shortcuts import render, redirect
from .forms import StudentForm
from django.contrib import messages
from django.contrib.auth import authenticate, login

def home(request):
    return render(request, 'app/home.html')

def colleges(request):
    colleges = ['SVECW', 'VIT', 'BVRIT']
    return render(request, 'app/colleges.html', {'colleges': colleges})

def students(request):
    students = [
        {'sno': 1, 'name': 'spandana', 'branch': 'CSE', 'age': 20},
        {'sno': 2, 'name': 'harika', 'branch': 'ECE', 'age': 17},
        {'sno': 3, 'name': 'gayathri', 'branch': 'EEE', 'age': 18},
        {'sno': 4, 'name': 'ayesha', 'branch': 'it', 'age': 20},
            {'sno': 5, 'name': 'deepu', 'branch': 'mech', 'age': 18},
    ]
    return render(request, 'app/students.html', {'students': students})

def address(request):
    return render(request, 'app/address.html')
from django.core.mail import send_mail
from django.conf import settings


def email(request):
    if request.method == "POST":
        subject = request.POST.get("subject")
        message = request.POST.get("message")
        recipients = request.POST.get("recipient")
        recipient_list = [
        'spandanaalla25@gmail.com',
        '24b01a1209@svecw.edu.in'
    ]

        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            recipient_list,
            fail_silently=False,
        )

        return HttpResponse("<h1>Email sent successfully </h1>")

    return render(request, "email.html")
    
def register(request):
    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponse("<h1>regestration sucessfully completed</h1>")
            return redirect('register') 
    else:
        form = StudentForm()

    return render(request, 'register.html', {'form': form})

def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")

