from django.shortcuts import render
from django.shortcuts import render
from .models import Specialty
from django.http import Http404
from django.views.generic import ListView
from .models import Specialty, Patient
from AppointmentApp.models import Appointment
from AppointmentApp.forms import AppointmentForm
from django.views.generic import CreateView
from django.urls import reverse_lazy
from django.views.generic import UpdateView
from django.views.generic import DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404

from django.urls import reverse
# Create your views here.
from django.http import HttpResponse
def Home(request,name):
    return HttpResponse(f'Hello, welcome to the Home page, {name}!')

def ListSpecialties(LoginRequiredMixin, request):
    specialties = Specialty.objects.all()
    return render(
        request, 'accounts/list_specialty.html',
        {'specialties': specialties}
    )
class ListSpecialtyView(ListView):
        model = Specialty
        template_name = 'accounts/list_specialty.html'
        context_object_name = 'specialties'


class AddSpecialtyView(CreateView):
    model = Specialty
    template_name = 'accounts/form.html'
    fields = ['name']
    success_url = reverse_lazy('listSpecialties')        
def DetailsSpecialty(request, id):
    try:
        specialty = Specialty.objects.get(pk=id)
    except Specialty.DoesNotExist:
        raise Http404('Spécialité inexistante')
    return render(request,
    'accounts/details_specialty.html',
    {'specialty': specialty})
class UpdateSpecialityView(UpdateView):
    model = Specialty
    fields = ['name']
    template_name = 'accounts/form.html'
    success_url = reverse_lazy('listSpecialties')

class DeleteSpecialityView (DeleteView):
    model = Specialty
    template_name = 'accounts/confirm_delete.html'
    success_url = reverse_lazy('listSpecialties')

class MesRdvs(ListView):
    context_object_name = 'listerendezvous'
    template_name = 'accounts/RendezVousbyPatient.html'
    def get_queryset(self):
        self.patient = get_object_or_404( Patient, pk=self.kwargs['user_id'])
        return Appointment.objects.filter(patient=self.patient).select_related('doctor')    
def get_context_data(self, **kwargs):
    context = super().get_context_data(**kwargs)
    context['patient'] = self.patient
    return context

class UpdateRdvView(UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name ='accounts/rdv_patient_form.html'
def get_success_url(self):
    return reverse('listeRendezVousByPatient',args=[self.object.patient_id])

class DeleteAppointement(DeleteView):
    model = Appointment
    template_name = 'accounts/confirm_rdv.html'
def get_success_url(self):
    return reverse('listeRendezVousByPatient',args=[self.object.patient_id])