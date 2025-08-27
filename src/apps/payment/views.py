from click_up.views import ClickWebhook

from apps.orders.models import Order, OrderPaymentStatus


class ClickWebhookAPIView(ClickWebhook):
    def successfully_payment(self, params):
        order: Order = Order.objects.filter(id=params.merchant_trans_id)

        order.payment_status = OrderPaymentStatus.PAID
        order.save()

    def cancelled_payment(self, params):
        order: Order = Order.objects.filter(id=params.merchant_trans_id)

        order.payment_status = OrderPaymentStatus.CANCELLED
        order.save()
