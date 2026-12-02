from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return render(request, "index.html")

def doctorAppointment(request):
    return render(request, "doctorAppointment.html")

def medicalRecords(request):
    return render(request, "medicalRecords.html")

def location(request):
    return render(request, "location.html")

def data(request, id):
    return render(request, "data.html")
