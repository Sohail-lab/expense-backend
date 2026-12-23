from decimal import Decimal
from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import F, Q

class AppUser(models.Model):
    user_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    superuser = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "users"

    def __str__(self):
        return f"{self.user_id} | {self.name} | {self.email} | {"superuser" if self.superuser else ""}"


class Session(models.Model):
    session_id = models.CharField(max_length=255, primary_key=True)
    user = models.ForeignKey(AppUser, on_delete=models.CASCADE, related_name="sessions")
    started_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(db_index=True)

    class Meta:
        db_table = "sessions"


class Secret(models.Model):
    user = models.OneToOneField(AppUser, on_delete=models.CASCADE, primary_key=True, related_name="secret")
    password = models.CharField(max_length=255, null=True, blank=True)
    oauth = models.JSONField(default=dict, blank=True)

    class Meta:
        db_table = "secrets"
