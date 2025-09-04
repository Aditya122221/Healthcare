from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    UserRegisterView, CustomTokenObtainPairView,
    PatientListCreateView, PatientRetrieveUpdateDestroyView,
    DoctorListCreateView, DoctorRetrieveUpdateDestroyView,
    PatientDoctorMappingListCreateView, PatientDoctorMappingRetrieveDestroyView,
    PatientDoctorsListView
)

urlpatterns = [
    # Authentication APIs
    path('auth/register/', UserRegisterView.as_view(), name='register'),
    path('auth/login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Patient Management APIs
    path('patients/', PatientListCreateView.as_view(), name='patient-list-create'),
    path('patients/<int:pk>/', PatientRetrieveUpdateDestroyView.as_view(), name='patient-retrieve-update-destroy'),

    # Doctor Management APIs
    path('doctors/', DoctorListCreateView.as_view(), name='doctor-list-create'),
    path('doctors/<int:pk>/', DoctorRetrieveUpdateDestroyView.as_view(), name='doctor-retrieve-update-destroy'),

    # Patient-Doctor Mapping APIs
    path('mappings/', PatientDoctorMappingListCreateView.as_view(), name='mapping-list-create'),
    path('mappings/<int:pk>/', PatientDoctorMappingRetrieveDestroyView.as_view(), name='mapping-retrieve-destroy'),
    path('mappings/<int:patient_id>/doctors/', PatientDoctorsListView.as_view(), name='patient-doctors-list'),
]
