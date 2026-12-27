from django.contrib.auth.models import AbstractUser
from django.db import models
from .managers import CustomUserManager


class CustomUser(AbstractUser):
    username = None
    email = models.EmailField(max_length=150,unique=True)
    
    objects = CustomUserManager()
    REQUIRED_FIELDS = []
    USERNAME_FIELD = 'email'
