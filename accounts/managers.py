from django.contrib.auth.models import BaseUserManager
from django.contrib.auth.hashers import make_password

class CustomUserManager(BaseUserManager):
    def _create_user(self,email,password,**extra_fields):
        if not email or not password:
            raise ValueError('вы не ввели пароль или email')
        user = self.model(email=email,**extra_fields)
        user.password=make_password(password)
        user.save(using=self._db)
        return user
    
    def create_user(self,email,password,**extra_fields):
        extra_fields.setdefault('is_staff',False)
        extra_fields.setdefault('is_superuser',False)
        return self._create_user(email,password,**extra_fields)
    
    def create_superuser(self,email,password,**extra_fields):
        extra_fields.setdefault('is_staff',True)
        extra_fields.setdefault('is_superuser',True)
        
        if extra_fields.get('is_staff') == False:
            raise ValueError('тут  вас либо администратор постави вас напишите ему или же произошло ошибка')
        if extra_fields.get('is_superuser') == False:
            raise ValueError('тут  вас либо администратор постави вас напишите ему или же произошла ошибка')
        return self._create_user(email,password,**extra_fields)
