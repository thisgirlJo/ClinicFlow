from rest_framework import serializers
from django.core.exceptions import ValidationError as DjangoValidationError
from .models import Appointment
from Users.serializers import UserProfileSerializer


class AppointmentSerializer(serializers.ModelSerializer):
    patient_detail = UserProfileSerializer(source='patient', read_only=True)
    doctor_detail = UserProfileSerializer(source='doctor', read_only=True)

    class Meta:
        model = Appointment
        fields = (
            'id', 'patient', 'doctor',
            'patient_detail', 'doctor_detail',
            'scheduled_at', 'duration_minutes',
            'status', 'reason', 'notes',
            'created_at', 'updated_at',
        )
        read_only_fields = ('id', 'created_at', 'updated_at', 'patient_detail', 'doctor_detail')

    def validate(self, attrs):
        # Build a temporary instance to run model-level clean()
        instance = self.instance
        data = dict(attrs)
        if instance:
            # For updates, merge existing values with incoming changes
            for field in ('patient', 'doctor', 'scheduled_at', 'duration_minutes', 'status'):
                data.setdefault(field, getattr(instance, field))

        temp = Appointment(**data)
        if instance:
            temp.pk = instance.pk
        try:
            temp.clean()
        except DjangoValidationError as e:
            raise serializers.ValidationError(e.message_dict if hasattr(e, 'message_dict') else e.messages)
        return attrs


class AppointmentCreateSerializer(serializers.ModelSerializer):
    """Used by patients to book appointments — patient is set automatically."""
    class Meta:
        model = Appointment
        fields = ('id', 'doctor', 'scheduled_at', 'duration_minutes', 'reason')
        read_only_fields = ('id',)

    def validate(self, attrs):
        request = self.context['request']
        attrs['patient'] = request.user

        temp = Appointment(**attrs)
        try:
            temp.clean()
        except DjangoValidationError as e:
            raise serializers.ValidationError(e.message_dict if hasattr(e, 'message_dict') else e.messages)
        return attrs

    def create(self, validated_data):
        return Appointment.objects.create(**validated_data)


class AppointmentStatusSerializer(serializers.ModelSerializer):
    """Used by doctors to update status and add notes."""
    class Meta:
        model = Appointment
        fields = ('id', 'status', 'notes')
        read_only_fields = ('id',)
