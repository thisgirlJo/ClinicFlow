from django.db import models
from django.conf import settings


class MedicalRecord(models.Model):
    patient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='medical_records',
        limit_choices_to={'role': 'patient'},
    )
    doctor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='created_records',
        limit_choices_to={'role': 'doctor'},
    )
    # Optionally link to the appointment that triggered this record
    appointment = models.OneToOneField(
        'appointments.Appointment',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='medical_record',
    )
    diagnosis = models.TextField()
    prescription = models.TextField(blank=True)
    lab_results = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return (
            f"Record #{self.pk} — {self.patient.get_full_name()} "
            f"by Dr. {self.doctor.get_full_name()} ({self.created_at.strftime('%Y-%m-%d')})"
        )
