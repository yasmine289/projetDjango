from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import (
    Home, DetailsSpecialty, ListSpecialtyView, AddSpecialtyView,
    UpdateSpecialityView, DeleteSpecialityView,
    MesRdvs, UpdateRdvView, DeleteAppointement,
)

urlpatterns = [
    path('home/<str:name>/', Home, name='home'),

    path('specialties/', ListSpecialtyView.as_view(), name='listSpecialties'),
    path('specialties/<int:id>/', DetailsSpecialty, name='detailsSpecialty'),
    path('specialties/create/', AddSpecialtyView.as_view(), name='createSpecialty'),
    path('specialities/<int:pk>/update/', UpdateSpecialityView.as_view(), name='updateSpeciality'),
    path('specialities/<int:pk>/delete/', DeleteSpecialityView.as_view(), name='deleteSpeciality'),

    path('login/', LoginView.as_view(template_name='accounts/login_form.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('patients/<int:user_id>/rendezvous/', MesRdvs.as_view(), name='listeRendezVousByPatient'),
    path('rendezvous/<int:pk>/update/', UpdateRdvView.as_view(), name='updateRDVByPatient'),
    path('rendezvous/<int:pk>/delete/', DeleteAppointement.as_view(), name='deleteRDVByPatient'),
]