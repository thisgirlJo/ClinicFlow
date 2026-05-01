from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Appointment
from .serializers import AppointmentSerializer, AppointmentCreateSerializer, AppointmentStatusSerializer
from .permissions import IsPatient, IsDoctor, IsOwnerPatientOrDoctor


class AppointmentListCreateView(generics.ListCreateAPIView):
    """
    GET  - List appointments (filtered by role).
    POST - Book a new appointment (patients only).
    """
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status', 'doctor', 'patient']
    search_fields = ['reason', 'doctor__first_name', 'doctor__last_name', 'patient__first_name']
    ordering_fields = ['scheduled_at', 'created_at', 'status']

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return AppointmentCreateSerializer
        return AppointmentSerializer

    def get_queryset(self):
        user = self.request.user
        if user.role == 'patient':
            return Appointment.objects.filter(patient=user)
        elif user.role == 'doctor':
            return Appointment.objects.filter(doctor=user)
        return Appointment.objects.none()

    def perform_create(self, serializer):
        if self.request.user.role != 'patient':
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied('Only patients can book appointments.')
        serializer.save()


class AppointmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    - View appointment details (patient or doctor involved).
    PATCH  - Update appointment details.
    DELETE - Cancel an appointment (soft cancel via status change).
    """
    permission_classes = [IsAuthenticated, IsOwnerPatientOrDoctor]

    def get_serializer_class(self):
        if self.request.method in ('PUT', 'PATCH') and self.request.user.role == 'doctor':
            return AppointmentStatusSerializer
        return AppointmentSerializer

    def get_queryset(self):
        user = self.request.user
        if user.role == 'patient':
            return Appointment.objects.filter(patient=user)
        elif user.role == 'doctor':
            return Appointment.objects.filter(doctor=user)
        return Appointment.objects.none()

    def destroy(self, request, *args, **kwargs):
        """Cancel instead of hard-delete."""
        appointment = self.get_object()
        if appointment.status in ('completed', 'cancelled'):
            return Response(
                {'detail': f'Cannot cancel an appointment that is already {appointment.status}.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        appointment.status = 'cancelled'
        appointment.save(update_fields=['status', 'updated_at'])
        return Response({'detail': 'Appointment cancelled.'}, status=status.HTTP_200_OK)


class DoctorListView(generics.ListAPIView):
    """List all doctors — accessible to authenticated users (for booking)."""
    from Users.models import User
    from Users.serializers import UserProfileSerializer

    permission_classes = [IsAuthenticated]
    serializer_class = None  # set dynamically below

    def get_serializer_class(self):
        from Users.serializers import UserProfileSerializer
        return UserProfileSerializer

    def get_queryset(self):
        from Users.models import User
        return User.objects.filter(role='doctor', is_active=True)
