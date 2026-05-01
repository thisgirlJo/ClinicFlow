from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsRecordPatientOrDoctor(BasePermission):
    """
    Object-level permission:
    - The patient whose record it is can only READ.
    - The doctor who created it can read and write.
    """
    message = 'You do not have permission to access this medical record.'

    def has_object_permission(self, request, view, obj):
        if obj.patient == request.user:
            return request.method in SAFE_METHODS
        return obj.doctor == request.user
