from django.db import models
from accounts.models import CustomUser 
from datetime import datetime





class SoftDeleteModel(models.Model):
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def delete(self, *args, **kwargs):
        self.is_deleted = True
        self.deleted_at = datetime.now()
        self.save()

    def hard_delete(self):
        return super().delete()

    class Meta:
        abstract = True


class Product(SoftDeleteModel):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    link = models.TextField()

    def __str__(self):
        return self.name


class Wishlist(SoftDeleteModel):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    products = models.ManyToManyField(Product)

    def __str__(self):
        return self.title



class Message(SoftDeleteModel):
    sender = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='messages_test')
    receiver = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(datetime.now())

    def __str__(self):
        return self.text
