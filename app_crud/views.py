from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.




from django.shortcuts import render
from rest_framework import generics
from .models import Patients
from .serializers import PatientsSerializer



# Create your views here.

class Patientlistcreate(generics.ListCreateAPIView):
    queryset =Patients.objects.all()
    serializer_class = PatientsSerializer


class PatientDetail(generics.ListCreateAPIView):
    queryset =Patients.objects.all()
    serializer_class = PatientsSerializer




# app_crud/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Patients
from django.views.decorators.http import require_http_methods

# LIST
def list_patients(request):
    patients = Patients.objects.all()
    return render(request,  {"patients": patients})

# ADD
def add_patient(request):
    if request.method == "POST":
        name = request.POST.get("Name")
        age = request.POST.get("Age")
        blood = request.POST.get("Blood_group")
        city = request.POST.get("City")
        phone = request.POST.get("Phone_number")

        Patients.objects.create(
            Name=name,
            Age=age,
            Blood_group=blood,
            City=city,
            Phone_number=phone,
        )
        return redirect("list-patients")
    return render(request)

# UPDATE
def update_patient(request, pk):
    patient = get_object_or_404(Patients, pk=pk)
    if request.method == "POST":
        patient.Name = request.POST.get("Name")
        patient.Age = request.POST.get("Age")
        patient.Blood_group = request.POST.get("Blood_group")
        patient.City = request.POST.get("City")
        patient.Phone_number = request.POST.get("Phone_number")
        patient.save()
        return redirect("list-patients")
    return render(request,  {"patient": patient})

# DELETE

def delete_patient(request, id):
    patient = Patients.objects.get(id=id)
    patient.delete()
    return HttpResponse({"Patient deleted successfully"})

class PatientDetail(generics.RetrieveUpdateDestroyAPIView):  # ✅ Correct
    queryset = Patients.objects.all()
    serializer_class = PatientsSerializer