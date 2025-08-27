from django.db import models
from django.utils.translation import gettext_lazy as _

from django.contrib.auth import get_user_model

from apps.accounts.models.specialization import Specialization
from apps.common.models import BaseModel

User = get_user_model()


class OrderPaymentStatus(models.TextChoices):
    PENDING = "pending", _("Pending")
    PAID = "paid", _("Paid")
    CANCELLED = "cancelled", _("Cancelled")


class OrderStatus(models.TextChoices):
    NEW = "new", _("New")
    ASSIGNED = "assigned", _("Assigned")
    IN_PROGRESS = "in_progress", _("In Progress")
    COMPLETED = "completed", _("Completed")
    REJECTED = "rejected", _("Rejected")


class Order(BaseModel):
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    worker = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="tasks")

    service_name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=12, decimal_places=2)

    payment_status = models.CharField(max_length=20, choices=OrderPaymentStatus.choices, default=OrderPaymentStatus.PENDING)
    status = models.CharField(max_length=20, choices=OrderStatus.choices, default=OrderStatus.NEW)

    specializations = models.ManyToManyField(Specialization, related_name="orders", blank=True)

    def __str__(self):
        return f"Order({self.client.get_full_name()}, {self.get_status_display()} | {self.get_payment_status_display()})"
