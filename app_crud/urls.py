from .views import Patientlistcreate, PatientDetail
from django.urls import path
from . import views
urlpatterns = [

    path("api/patients/", Patientlistcreate.as_view(), name="patient-list-create"),
    path("api/patients/<int:pk>/", PatientDetail.as_view(), name="patient-detail"),
    path("add/", views.add_patient, name="add-patient"),
    path("list/", views.list_patients, name="list-patients"),
    path("update/<int:pk>/", views.update_patient, name="update-patient"),
    path("api/patients/delete/<int:id>/", views.delete_patient, name="delete-patient"),




]


