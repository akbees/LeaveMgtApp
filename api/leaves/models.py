from django.db import models


class LeaveType(models.Model):
    name = models.CharField(max_length=100, unique=True)
    permitted_days_per_year = models.PositiveIntegerField()
    description = models.TextField(blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(permitted_days_per_year__gt=0),
                name="leave_type_positive_days",
            ),
        ]

    def __str__(self):
        return self.name


class LeaveRequest(models.Model):
    employee = models.ForeignKey(
        "accounts.Employee",
        on_delete=models.PROTECT,
        related_name="leave_requests",
    )
    leave_type = models.ForeignKey(
        LeaveType,
        on_delete=models.PROTECT,
        related_name="leave_requests",
    )
    start_date = models.DateField()
    end_date = models.DateField()
    total_days = models.PositiveIntegerField()
    reason = models.TextField()

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(end_date__gte=models.F("start_date")),
                name="leave_request_valid_date_range",
            ),
            models.CheckConstraint(
                condition=models.Q(total_days__gt=0),
                name="leave_request_positive_total_days",
            ),
        ]

    def __str__(self):
        return f"Leave request #{self.pk}"


class RequestDecision(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"

    leave_request = models.OneToOneField(
        LeaveRequest,
        on_delete=models.CASCADE,
        related_name="decision",
    )
    approver = models.ForeignKey(
        "accounts.Employee",
        on_delete=models.PROTECT,
        related_name="leave_decisions",
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )
    comments = models.TextField(blank=True)

    def __str__(self):
        return f"Decision for leave request #{self.leave_request_id}"
