from rest_framework import serializers

from apps.accounts.models.specialization import Specialization


class SpecializationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Specialization
        fields = "__all__"
