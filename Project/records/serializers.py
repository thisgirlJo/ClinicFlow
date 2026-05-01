from rest_framework import serializers
from .models import MedicalRecord
from Users.serializers import UserProfileSerializer


class MedicalRecordSerializer(serializers.ModelSerializer):
    patient_detail = UserProfileSerializer(source='patient', read_only=True)
    doctor_detail = UserProfileSerializer(source='doctor', read_only=True)

    class Meta:
        model = MedicalRecord
        fields = (
            'id', 'patient', 'doctor', 'appointment',
            'patient_detail', 'doctor_detail',
            'diagnosis', 'prescription', 'lab_results', 'notes',
            'created_at', 'updated_at',
        )
        read_only_fields = ('id', 'created_at', 'updated_at', 'patient_detail', 'doctor_detail')


class MedicalRecordCreateSerializer(serializers.ModelSerializer):
    """
    Used by doctors to create records.
    The doctor field is automatically set from the request user.
    """
    class Meta:
        model = MedicalRecord
        fields = ('id', 'patient', 'appointment', 'diagnosis', 'prescription', 'lab_results', 'notes')
        read_only_fields = ('id',)

    def validate(self, attrs):
        request = self.context['request']
        appointment = attrs.get('appointment')
        patient = attrs.get('patient')

        # If an appointment is supplied, ensure it belongs to this doctor and patient
        if appointment:
            if appointment.doctor != request.user:
                raise serializers.ValidationError(
                    {'appointment': 'You can only create records for your own appointments.'}
                )
            if patient and appointment.patient != patient:
                raise serializers.ValidationError(
                    {'patient': 'Patient does not match the appointment patient.'}
                )
            # Auto-fill patient from appointment if not specified
            if not patient:
                attrs['patient'] = appointment.patient

        return attrs

    def create(self, validated_data):
        validated_data['doctor'] = self.context['request'].user
        return MedicalRecord.objects.create(**validated_data)
