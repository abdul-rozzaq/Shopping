from apps.orders.models import Order
from click_up import ClickUp
from django.conf import settings


click_up = ClickUp(
    service_id=settings.CLICK_SERVICE_ID,
    merchant_id=settings.CLICK_MERCHANT_ID,
)


def create_payment_link(order: Order, request=None):
    """To'lov havolasini yaratish"""

    paylink = click_up.initializer.generate_pay_link(
        id=order.id,
        amount=order.price,
        return_url=request.build_absolute_uri("/") if request else None,
    )

    return paylink
