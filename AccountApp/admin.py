from django.contrib import admin
from .models import User, Doctor, Patient, Specialty

# Register your models here.
@admin.register(User)
class UserAdminPerso(admin.ModelAdmin):
    list_display = (
        'id', 'username', 'email',
        'first_name', 'last_name', 'is_active',
    )
    list_filter = ('is_active',)
    list_editable = ('is_active',)
    search_fields = ('username', 'email',)
    list_per_page = 2
    ordering = ('username',)


@admin.register(Doctor)
class DoctorAdminPerso(admin.ModelAdmin):
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)
    list_display = (
        'id', 'username', 'license_number',
        'phone', 'first_name', 'last_name',
    )
    list_filter = ('specialties',)
    list_editable = ('phone',)
    search_fields = ('username', 'license_number',)
    list_per_page = 2
    ordering = ('username',)


@admin.register(Patient)
class PatientAdminPerso(admin.ModelAdmin):
    list_display = (
        'id', 'username', 'national_id',
        'phone', 'birth_date',
    )
    list_filter = ('birth_date',)
    list_editable = ('phone',)
    search_fields = ('username', 'national_id',)
    list_per_page = 2
    ordering = ('birth_date',)


@admin.register(Specialty)
class SpecialtyAdminPerso(admin.ModelAdmin):
    list_display = ('id', 'name',)
    list_filter = ('name',)
    list_editable = ('name',)
    search_fields = ('name',)
    list_per_page = 2
    ordering = ('name',)