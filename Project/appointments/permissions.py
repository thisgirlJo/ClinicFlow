from rest_framework.permissions import BasePermission


class IsPatient(BasePermission):
    """Allow access only to users with the 'patient' role."""
    message = 'Only patients are allowed to perform this action.'

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == 'patient')


class IsDoctor(BasePermission):
    """Allow access only to users with the 'doctor' role."""
    message = 'Only doctors are allowed to perform this action.'

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == 'doctor')


class IsOwnerPatientOrDoctor(BasePermission):
    """
    Object-level permission: allow only the patient or doctor
    involved in an appointment to access it.
    """
    message = 'You do not have permission to access this appointment.'

    def has_object_permission(self, request, view, obj):
        return obj.patient == request.user or obj.doctor == request.user
