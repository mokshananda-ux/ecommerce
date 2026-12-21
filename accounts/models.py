from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

# Create your models here.

class MyAccountManager(BaseUserManager):
    def create_user(self, nombre, apellidos, username, email, password=None):
        if not email:
            raise ValueError("El usuario debe tener un correo electrónico")
        if not username:
            raise ValueError("El usuario debe tener un nombre de usuario")

        user = self.model(
            email=self.normalize_email(email),
            username=username,
            nombre=nombre,
            apellidos=apellidos,
        )

        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, nombre, apellidos, username, email, password):
        user = self.create_user(
            email=self.normalize_email(email),
            username=username,
            password=password,
            nombre=nombre,
            apellidos=apellidos,
        )
        user.is_admin = True
        user.is_active = True
        user.is_staff = True
        user.is_superadmin = True
        user.save(using=self._db)
        return user


class Account(AbstractBaseUser):
    nombre = models.CharField(max_length=50, verbose_name="nombre")
    apellidos = models.CharField(max_length=50, verbose_name="apellidos")
    email = models.EmailField(verbose_name="correo electrónico", max_length=100, unique=True)
    username = models.CharField(max_length=50, unique=True)
    objects = MyAccountManager()
    
    date_joined = models.DateTimeField(verbose_name="día de registro", auto_now_add=True)
    last_login = models.DateTimeField(verbose_name="último inicio de sesión", auto_now=True)
    is_admin = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superadmin = models.BooleanField(default=False)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username", "nombre", "apellidos"]

    class Meta:
        verbose_name = "cuenta"
        verbose_name_plural = "cuentas"
        ordering = ["-date_joined"]
        indexes = [
            models.Index(fields=["email", "username"]),
        ]

    def __str__(self):
        return self.email

    def has_perm(self, perm, obj=None):
        return self.is_admin

    def has_module_perms(self, add_label):
        return True

