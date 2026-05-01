from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
from django.utils import timezone


class Appointment(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    )

    patient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='patient_appointments',
        limit_choices_to={'role': 'patient'},
    )
    doctor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='doctor_appointments',
        limit_choices_to={'role': 'doctor'},
    )
    scheduled_at = models.DateTimeField()
    duration_minutes = models.PositiveIntegerField(default=30)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    reason = models.TextField(blank=True)
    notes = models.TextField(blank=True, help_text='Doctor notes after the visit')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['scheduled_at']

    def __str__(self):
        return (
            f"Appointment: {self.patient.get_full_name()} → Dr. {self.doctor.get_full_name()} "
            f"@ {self.scheduled_at.strftime('%Y-%m-%d %H:%M')}"
        )

    def clean(self):
        """Prevent double-booking a doctor in the same time window."""
        if not self.scheduled_at:
            return

        from datetime import timedelta
        end_time = self.scheduled_at + timedelta(minutes=self.duration_minutes)

        overlapping = Appointment.objects.filter(
            doctor=self.doctor,
            status__in=('pending', 'confirmed'),
            scheduled_at__lt=end_time,
        ).exclude(pk=self.pk)

        for appt in overlapping:
            appt_end = appt.scheduled_at + timedelta(minutes=appt.duration_minutes)
            if appt_end > self.scheduled_at:
                raise ValidationError(
                    f"Doctor {self.doctor.get_full_name()} already has an appointment "
                    f"from {appt.scheduled_at.strftime('%H:%M')} to {appt_end.strftime('%H:%M')} "
                    f"on {appt.scheduled_at.strftime('%Y-%m-%d')}."
                )

        if self.scheduled_at < timezone.now():
            raise ValidationError("Cannot schedule an appointment in the past.")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
