import json
from channels.generic.websocket import AsyncWebsocketConsumer

class ChikiConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.maath_id = self.scope['url_route']['kwargs']['maath_id']
        self.room_group_name = f'chiki_{self.maath_id}'

        # // join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()

    async def disconnect(self, close_code):
        # // leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    # // receive from websocket
    async def receive(self, text_data):
        d = json.loads(text_data)
        # // message should contain updated state
        # // todo: notify others! 📢
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chiki_message',
                'message': d
            }
        )

    # // receive from room group
    async def chiki_message(self, event):
        m = event['message']

        # // send to websocket
        await self.send(text_data=json.dumps(m))
