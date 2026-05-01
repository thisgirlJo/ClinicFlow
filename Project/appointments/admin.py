from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'scheduled_at', 'duration_minutes', 'status', 'created_at')
    list_filter = ('status', 'scheduled_at', 'doctor')
    search_fields = ('patient__username', 'patient__email', 'doctor__username', 'doctor__email', 'reason')
    ordering = ('-scheduled_at',)
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Participants', {'fields': ('patient', 'doctor')}),
        ('Schedule', {'fields': ('scheduled_at', 'duration_minutes')}),
        ('Details', {'fields': ('status', 'reason', 'notes')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )
