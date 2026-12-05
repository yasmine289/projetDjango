from django.urls import path
from .views import Home


from .views import Home, DetailsSpecialty, ListSpecialtyView, AddSpecialtyView


urlpatterns = [
path('home/<str:name>/', Home, name='home'),
#path('specialties/', ListSpecialties,name='listSpecialties'),
path('specialties/<int:id>/', DetailsSpecialty,
name='detailsSpecialty'),
path('specialties/', ListSpecialtyView.as_view(),
name='listSpecialties'),
path('specialties/create/',AddSpecialtyView.as_view(),
name='createSpecialty'),
]