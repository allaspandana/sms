from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

college={
    
    'svecw':"shri vishnu",
    'vit':"vishnu"
}

def home(request):

    return HttpResponse("welcome to  home page")

def branch(request,college):
    clg=colleges[college]
    return HttpResponse(f"i am {clg} ")
def index(request):
    return HttpResponse("Index page of app level")

from django.shortcuts import render

def branch(request, college):
    colleges = {
        "vecw": ["CSE", "ECE", "EEE"],
        "vvit": ["CSE", "IT", "MECH"],
        "vrsec": ["CSE", "AI", "DS"]
    }

    clg = colleges[college]
    return render(request, "branches.html", {"branches": clg})
