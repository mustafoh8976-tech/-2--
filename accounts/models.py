from django.contrib.auth.models import AbstractUser
from django.db import models
from .managers import CustomUserManager


class CustomUser(AbstractUser):
    email = models.EmailField(max_length=150,unique=True, null=True, blank=True)
    
    objects = CustomUserManager()
    REQUIRED_FIELDS = ['email']
    USERNAME_FIELD = 'username'
