import json

from channels.generic.websocket import AsyncWebsocketConsumer


class ClientNotificationConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        self.user = self.scope["user"]

        if self.user.is_anonymous:
            await self.close()
        else:
            await self.channel_layer.group_add(f"user_{self.user.id}", self.channel_name)
            await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(f"user_{self.user.id}", self.channel_name)

    async def receive(self, text_data):
        await self.send(text_data=json.dumps({"message": text_data}))

    async def send_order_notification(self, event):
        await self.send(text_data=json.dumps({"type": "order_notification", "data": event["data"]}))
