from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response

from .serializers import *
from .models import *


class ProductViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]

    queryset = Product.objects.filter(is_deleted=False)
    serializer_class = ProductSerializers


    @action(detail=True, methods=["get"])
    def hard_delete(self, request, pk=None):
        queryset = self.queryset
        product = queryset.filter(id=pk).first()

        if product:
            product.hard_delete()
            return Response({"message": "product deleted forewer"})
        else:
            return Response({"error": "Product not found"})

    @action(detail=True, methods=["get"])
    def restore(self, request, pk=None):
        queryset = Product.objects.filter(id=pk, is_deleted=True).first()

        if queryset:
            queryset.is_deleted = False
            queryset.deleted_at = None
            queryset.save()
            return Response({"message": "Product restored successfully!"})
        
        else:
            return Response({"error": "Product not found or isn't deleted"})


class WishlistViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]

    queryset = Wishlist.objects.filter(is_deleted=False)
    serializer_class = WishlistSerializers


    @action(detail=True, methods=["get"])
    def hard_delete(self, request, pk=None):
        queryset = self.queryset
        wishlist = queryset.filter(id = pk).first()

        if wishlist:
            wishlist.hard_delete()
            return Response({"message": "wishlist deleted forewer"})
        
        else:
            return Response({"error": "Wishlist not found"})




    @action(detail=True, methods=["get"])
    def restore(self, request, pk=None):
        queryset = Wishlist.objects.filter(id=pk, is_deleted=True).first()
        if queryset:
            queryset.is_deleted = False
            queryset.deleted_at = None
            queryset.save()
            return Response({"message": "Wishlist restored successfully!"})
        
        else:
            return Response({"error": "Wishlist not found or isn't deleted"})


class MessageViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]

    queryset = Message.objects.filter(is_deleted=False)
    serializer_class = MessageSerializers



    @action(detail=True, methods=["get"])
    def hard_delete(self, request, pk=None):
        queryset = self.queryset
        message = queryset.filter(id=pk).first()

        if message:
            message.hard_delete()
            return Response({"message": "message deleted forewer"})
        else:
            return Response({"error": "Message not found"})
    

    @action(detail=True, methods=["get"])
    def restore(self, request, pk=None):
        queryset = Message.objects.filter(id=pk, is_deleted=True).first()
        if queryset:
            queryset.is_deleted = False
            queryset.deleted_at = None
            queryset.save()
            return Response({"message": "Message restored successfully!"})
        
        else:
            return Response({"error": "Message not found or isn't deleted"})
