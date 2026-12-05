from django.contrib import admin
from .models import Appointment
# Register your models here.
#admin.site.register(Appointment)
from django.utils import timezone


class DateAppointmentFilter(admin.SimpleListFilter):
    title = 'Date de rendez-vous'
    parameter_name = 'appointment_period'
    def lookups(self, request, model_admin):
        return (
        ('today', 'Today'),
        ('upcoming', 'Upcoming'),
        ('past', 'Past'),
        )
    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)
        elif self.value() == 'upcoming':
            return queryset.filter(appointment_date__date__gt=today)
        elif self.value() == 'past':
            return queryset.filter(appointment_date__date__lt=today)
        return queryset
    

@admin.register(Appointment)
class AppointmentAdminPerso(admin.ModelAdmin):
    @admin.action(description='Confirmer')

    def confirmed_appointment(modeladmin, request, queryset):
        queryset.update(status='CONFIRMED')
    actions = [confirmed_appointment]
    list_display = (
        'id', 'reason', 'status',
         'appointment_date',
        'doctor', 'patient',
    )
    list_filter = ('status', 'appointment_date',DateAppointmentFilter)
    list_editable = ('status',)
    search_fields = ('duration_minutes',
'doctor__username',)
    list_per_page = 2
    ordering = ('appointment_date',)
    

