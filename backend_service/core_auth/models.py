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


class Group(models.Model):
    group_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    members = models.ManyToManyField(AppUser, related_name="expense_groups", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "expense_groups"


class Transaction(models.Model):
    txn_id = models.AutoField(primary_key=True)
    group = models.ForeignKey(Group, on_delete=models.PROTECT, related_name="transactions")
    credit_user = models.ForeignKey(AppUser, on_delete=models.PROTECT, related_name="paid_transactions")
    initial_amount = models.DecimalField(
        max_digits=4, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))]  # bump before prod
    )
    description = models.TextField(blank=True, default="")
    split_transaction = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "transactions"
        indexes = [
            models.Index(fields=["group", "credit_user"], name="group_credit_user_idx"),
        ]
        constraints = [
            models.CheckConstraint(condition=Q(initial_amount__gt=0), name="initial_amount_positive"),
        ]


class TransactionsSplit(models.Model):
    txn = models.ForeignKey(Transaction, on_delete=models.CASCADE, related_name="split_transactions")
    debt_user = models.ForeignKey(AppUser, on_delete=models.PROTECT, related_name="owed_splits")
    share_amount = models.DecimalField(
        max_digits=4, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))]
    )
    remaining_amount = models.DecimalField(
        max_digits=4, decimal_places=2, validators=[MinValueValidator(Decimal("0.00"))]
    )
    payments_till_now = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "transactions_split"
        indexes = [
            models.Index(fields=["debt_user", "remaining_amount"], name="debt_user_remaining_idx"),
        ]
        constraints = [
            models.UniqueConstraint(fields=["txn", "debt_user"], name="uniq_txn_debt_user"),
            models.CheckConstraint(condition=Q(share_amount__gt=0), name="share_amount_positive"),
            models.CheckConstraint(condition=Q(remaining_amount__gte=0), name="remaining_amount_non_negative"),
            models.CheckConstraint(condition=Q(remaining_amount__lte=F("share_amount")), name="remaining_lte_share"),
        ]


class Settlement(models.Model):
    settlement_id = models.AutoField(primary_key=True)
    split = models.ForeignKey(TransactionsSplit, on_delete=models.PROTECT, related_name="settlements")
    amount_paid = models.DecimalField(
        max_digits=4, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))]
    )
    note = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "settlements"
        constraints = [
            models.CheckConstraint(condition=Q(amount_paid__gt=0), name="amount_paid_positive"),
        ]