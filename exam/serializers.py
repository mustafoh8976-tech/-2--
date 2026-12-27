from .models import *
from rest_framework.serializers import ModelSerializer


class ProductSerializers(ModelSerializer):
    class Meta:
        model = Product
        fields = ['name', 'price', 'description', 'link']





class WishlistSerializers(ModelSerializer):
    class Meta:
        model = Wishlist
        fields = ['user', 'title', 'products']

    def to_representation(self, instance):
        data = super().to_representation(instance)

        if instance.user:
            data['user'] = instance.user.username

        return data


class MessageSerializers(ModelSerializer):
    class Meta:
        model = Message
        fields = ['sender', 'receiver', 'text', 'created_at']

    def to_representation(self, instance):
        data = super().to_representation(instance)

        if instance.sender:
            data['sender'] = instance.sender.username

        if instance.receiver:
            data['receiver'] = instance.receiver.username

        return data
