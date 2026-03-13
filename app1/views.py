from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Contact

def index(request):
    return render(request,'index.html')

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        phnno = request.POST.get("phnno")
        email = request.POST.get("email")
        messages = request.POST.get("messages")

        Contact.objects.create(
            name=name,
            phnno=phnno,
            email=email,
            messages=messages
        )

    return render(request, 'contact.html')


def services(request):
    return render(request,'services.html')

def about(request):
    return render(request,'about.html')
