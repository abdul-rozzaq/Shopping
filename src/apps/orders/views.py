from django.db.models import Q

from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status


from apps.accounts.models.user import User, UserRoles
from apps.common.permissions import IsAdmin, IsWorker
from apps.common.serializers import EmptySerializer
from apps.orders.permissions import CanCreateOrder, CanEditOrDeleteOrder
from apps.orders.services.order_service import OrderService

from .models import Order
from .serializers import CreateOrderSerializer, GetOrderSerializer, AssignWorkerSerializer
from django_filters.rest_framework import DjangoFilterBackend


class OrderViewSet(ModelViewSet):
    """
    Buyurtmalarni boshqarish uchun ViewSet.

    list:
        Barcha buyurtmalarni ko'rish.
        Client faqat o'z buyurtmalarini ko'radi.
        Worker esa o'ziga tegishli yoki hali biriktirilmagan buyurtmalarni ko'radi.
        Admin hamma buyurtmalarni ko'ra oladi.

    create:
        Client tomonidan yangi buyurtma yaratish.
        Worker va Admin buyurtma yarata olmaydi.

    retrieve:
        Buyurtma ID bo'yicha bitta buyurtmani olish.
        Faqat tegishli foydalanuvchi (client yoki worker) ko'rishi mumkin.

    update:
        Buyurtmani yangilash.
        Faqat Client o'z buyurtmasini tahrir qila oladi (pending statusida bo'lsa).

    partial_update:
        Buyurtmani qisman yangilash (masalan, faqat izohini o'zgartirish).

    destroy:
        Buyurtmani o'chirish.
        Faqat Client o'zining pending statusidagi buyurtmasini o'chira oladi.

    accept:
        Worker buyurtmani qabul qiladi.
        Shartlar:
            * Buyurtma hali biriktirilmagan bo'lishi kerak.
            * Worker specialization buyurtmaning specialization’iga mos bo'lishi kerak.
        Status: `assigned`.

    start:
        Worker buyurtmani boshlaydi.
        Faqat buyurtmaga biriktirilgan worker ishlata oladi.
        Status: `in_progress`.

    complete:
        Worker buyurtmani yakunlaydi.
        Faqat buyurtmaga biriktirilgan worker ishlata oladi.
        Status: `completed`.

    reject:
        Worker buyurtmani rad etadi.
        Faqat buyurtmaga biriktirilgan worker ishlata oladi.
        Status: `rejected`.

    assign:
        Admin worker’ga buyurtma biriktiradi.
        Request’da worker id yuboriladi.
        Status: `assigned`.
    """

    permission_classes = [CanCreateOrder, CanEditOrDeleteOrder]
    serializer_class = GetOrderSerializer
    create_serializer_class = CreateOrderSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["specializations", "status", "payment_status"]

    queryset = Order.objects.none()

    def _base_queryset(self):
        return Order.objects.select_related("client", "worker").prefetch_related(
            "specializations",
            "client__specializations",
            "worker__specializations",
        )

    def get_queryset(self):
        user: User = self.request.user
        base_qs = self._base_queryset()

        if user.is_anonymous:
            return super().get_queryset()

        if user.role == UserRoles.ADMIN:
            return base_qs.all()

        elif user.role == UserRoles.CLIENT:
            return base_qs.filter(client=user)

        elif user.role == UserRoles.WORKER:
            return base_qs.filter(Q(worker=user) | Q(worker=None))

    def get_serializer_class(self):
        if self.action in ("create", "update", "partial_update"):
            return getattr(self, "create_serializer_class", self.serializer_class)

        return self.serializer_class

    def get_permissions(self):

        permissions = self.permission_classes

        if self.action == "create":
            self.permission_classes = [CanCreateOrder]

        elif self.action in ["accept", "start", "complete"]:
            permissions = [IsWorker]

        elif self.action in ["assign"]:
            permissions = [IsAdmin]

        return [permission() for permission in permissions]

    @action(detail=True, methods=("post",), url_path="accept", serializer_class=EmptySerializer)
    def accept(self, request, pk=None):
        order = self.get_object()
        data = OrderService.accept_order(order, request.user, request=request)
        return Response(data, status=status.HTTP_200_OK)

    @action(detail=True, methods=("post",), url_path="start", serializer_class=EmptySerializer)
    def start(self, request, pk=None):
        order = self.get_object()
        data = OrderService.start_order(order, request.user, request=request)
        return Response(data, status=status.HTTP_200_OK)

    @action(detail=True, methods=("post",), url_path="complete", serializer_class=EmptySerializer)
    def complete(self, request, pk=None):
        order = self.get_object()
        data = OrderService.complete_order(order, request.user, request=request)
        return Response(data, status=status.HTTP_200_OK)

    @action(detail=True, methods=("post",), url_path="reject", serializer_class=EmptySerializer)
    def reject(self, request, pk=None):
        order = self.get_object()
        data = OrderService.reject_order(order, request.user, request=request)
        return Response(data, status=status.HTTP_200_OK)

    @action(detail=True, methods=("post",), url_path="assign", serializer_class=AssignWorkerSerializer)
    def assign(self, request, pk=None):
        order = self.get_object()

        serializer = AssignWorkerSerializer(data=request.data, context={"order": order})
        serializer.is_valid(raise_exception=True)
        worker = serializer.validated_data["worker"]

        data = OrderService.assign_order(order, request.user, worker, request=request)
        return Response(data, status=status.HTTP_200_OK)
