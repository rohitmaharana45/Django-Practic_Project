from django.urls import path, include
from .views import index, doctorAppointment, medicalRecords, location, data

urlpatterns = [
    path('', index, name="home"),
    path('doctorAppointment', doctorAppointment, name="doctorAppointment"),
    path('medicalRecords', medicalRecords, name="medicalRecords"),
    path('location', location, name="location"),
    path('data/<int:id>', data, name="data")
]