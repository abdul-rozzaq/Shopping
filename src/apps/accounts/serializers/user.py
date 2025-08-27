from rest_framework import serializers

from apps.orders.models import User

from .specialization import SpecializationSerializer


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    specializations = SpecializationSerializer(many=True, read_only=True)

    class Meta:
        model = User
        fields = ["id", "username", "first_name", "last_name", "email", "password", "role", "specializations", "gender"]
        read_only_fields = ["id", "role", "specializations", "gender"]

    def validate_password(self, value):
        # password_validation.validate_password(value)

        return value

    def create(self, validated_data):

        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"],
            first_name=validated_data.get("first_name"),
            last_name=validated_data.get("last_name"),
        )

        return user


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()
