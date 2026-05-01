from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import MedicalRecord
from .serializers import MedicalRecordSerializer, MedicalRecordCreateSerializer
from .permissions import IsRecordPatientOrDoctor


class MedicalRecordListCreateView(generics.ListCreateAPIView):
    """
    GET  - List medical records (filtered by role).
    POST - Create a new medical record (doctors only).
    """
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['patient', 'doctor', 'appointment']
    search_fields = ['diagnosis', 'prescription', 'patient__first_name', 'patient__last_name']
    ordering_fields = ['created_at']

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return MedicalRecordCreateSerializer
        return MedicalRecordSerializer

    def get_queryset(self):
        user = self.request.user
        if user.role == 'patient':
            return MedicalRecord.objects.filter(patient=user)
        elif user.role == 'doctor':
            return MedicalRecord.objects.filter(doctor=user)
        return MedicalRecord.objects.none()

    def perform_create(self, serializer):
        if self.request.user.role != 'doctor':
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied('Only doctors can create medical records.')
        serializer.save()


class MedicalRecordDetailView(generics.RetrieveUpdateAPIView):
    """
    GET   - View a medical record.
    PATCH - Update a medical record (doctor only).
    """
    permission_classes = [IsAuthenticated, IsRecordPatientOrDoctor]

    def get_serializer_class(self):
        if self.request.method in ('PUT', 'PATCH'):
            return MedicalRecordCreateSerializer
        return MedicalRecordSerializer

    def get_queryset(self):
        user = self.request.user
        if user.role == 'patient':
            return MedicalRecord.objects.filter(patient=user)
        elif user.role == 'doctor':
            return MedicalRecord.objects.filter(doctor=user)
        return MedicalRecord.objects.none()
