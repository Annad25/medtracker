from datetime import timedelta
from rest_framework import serializers
from .models import MedicationDose, WellnessLog

class MedicationDoseSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicationDose
        fields = ['id', 'taken_at', 'dose', 'injection_site', 'notes']

    def validate(self, attrs):
        user = self.context['request'].user
        taken_at = attrs.get('taken_at')

        if taken_at is None:
            raise serializers.ValidationError({'taken_at': 'This field is required.'})

        # Check if user has taken a dose in the last 7 days
        last = MedicationDose.objects.filter(user=user).order_by('-taken_at').first()
        if last:
            next_allowed = last.taken_at + timedelta(days=7)
            if taken_at < next_allowed:
                raise serializers.ValidationError({
                    'non_field_errors': [
                        f'Only one dose allowed every 7 days. Next allowed after {next_allowed.isoformat()}.'
                    ]
                })

        return attrs

    def create(self, validated_data):
        return MedicationDose.objects.create(user=self.context['request'].user, **validated_data)


class WellnessLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = WellnessLog
        fields = ['id', 'date', 'symptoms', 'severity', 'notes']

    def validate_severity(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("Severity must be between 1 and 5.")
        return value

    def create(self, validated_data):
        return WellnessLog.objects.create(user=self.context['request'].user, **validated_data)
