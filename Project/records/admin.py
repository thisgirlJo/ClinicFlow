from django.contrib import admin
from .models import MedicalRecord


@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'appointment', 'created_at')
    list_filter = ('doctor', 'created_at')
    search_fields = (
        'patient__username', 'patient__email',
        'doctor__username', 'doctor__email',
        'diagnosis',
    )
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Participants', {'fields': ('patient', 'doctor', 'appointment')}),
        ('Medical Information', {'fields': ('diagnosis', 'prescription', 'lab_results', 'notes')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )
