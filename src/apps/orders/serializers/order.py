from rest_framework import serializers

from apps.accounts.models import User, UserRoles
from apps.accounts.serializers import SpecializationSerializer, UserSerializer
from apps.common.utils import create_payment_link
from apps.orders.models import Order, OrderPaymentStatus


class CreateOrderSerializer(serializers.ModelSerializer):
    client = serializers.HiddenField(default=serializers.CurrentUserDefault())
    payment_link = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = "__all__"

    def get_payment_link(self, obj):
        request = self.context.get("request")

        if obj.payment_status == OrderPaymentStatus.PENDING:
            return create_payment_link(obj, request=request)


class GetOrderSerializer(serializers.ModelSerializer):
    client = UserSerializer()
    worker = UserSerializer()
    specializations = SpecializationSerializer(many=True)

    payment_link = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = "__all__"

    def get_payment_link(self, obj):
        request = self.context.get("request")

        if obj.payment_status == OrderPaymentStatus.PENDING:
            return create_payment_link(obj, request=request)


class AssignWorkerSerializer(serializers.Serializer):
    worker = serializers.PrimaryKeyRelatedField(queryset=User.objects.filter(role=UserRoles.WORKER))
    force = serializers.BooleanField(default=False)

    def validate(self, attrs):
        order: Order = self.context.get("order")

        if order is None:
            raise serializers.ValidationError("Order instance required in serializer context.")

        #! specialization tekshiruvi (agar kerak bo'lsa qayta yoqiladi)

        # worker = attrs["worker"]
        # force = attrs.get("force", False)

        # if order.specializations.exists() and not worker.specializations.filter(pk__in=order.specializations.values_list("pk", flat=True)).exists() and not force:
        #     raise serializers.ValidationError("Worker specializations don't match. Set force=True to override.")

        return attrs
