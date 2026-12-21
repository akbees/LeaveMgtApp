from rest_framework import serializers
from django.db import transaction
from django.db.models import Sum
from accounts.models import Employee, Role
from .models import LeaveType, LeaveRequest, RequestDecision


class LeaveTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = LeaveType
        fields = ("id", "name", "permitted_days_per_year", "description")


class ManagerSerializer(serializers.ModelSerializer):
    department = serializers.CharField(source="department.name", read_only=True)

    class Meta:
        model = Employee
        fields = ("id", "first_name", "last_name", "department")


class EmployeeSummarySerializer(serializers.ModelSerializer):
    department = serializers.CharField(source="department.name", read_only=True)

    class Meta:
        model = Employee
        fields = ("id", "first_name", "last_name", "department")


class RequestDecisionDetailSerializer(serializers.ModelSerializer):
    approver = EmployeeSummarySerializer(
        source="approver",
        read_only=True,
    )

    class Meta:
        model = RequestDecision
        fields = ("id", "status", "comments", "approver")
        read_only_fields = fields


class LeaveRequestListSerializer(serializers.ModelSerializer):
    leave_type = LeaveTypeSerializer(read_only=True)
    decision = RequestDecisionDetailSerializer(read_only=True)

    class Meta:
        model = LeaveRequest
        fields = (
            "id",
            "leave_type",
            "start_date",
            "end_date",
            "total_days",
            "reason",
            "decision",
        )
        read_only_fields = fields


class ManagerLeaveRequestListSerializer(LeaveRequestListSerializer):
    employee = EmployeeSummarySerializer(read_only=True)

    class Meta(LeaveRequestListSerializer.Meta):
        fields = LeaveRequestListSerializer.Meta.fields + ("employee",)


class EmployeeLeaveRequestListSerializer(LeaveRequestListSerializer):

    class Meta(LeaveRequestListSerializer.Meta):
        fields = LeaveRequestListSerializer.Meta.fields + ("approver",)


class CreateLeaveRequestSerializer(serializers.Serializer):
    leaveType = serializers.PrimaryKeyRelatedField(
        queryset=LeaveType.objects.all(),
        source="leave_type",
    )
    StartDate = serializers.DateField(source="start_date")
    EndDate = serializers.DateField(source="end_date")
    TotalDays = serializers.IntegerField(source="total_days", min_value=1)
    Reason = serializers.CharField(source="reason")
    approver = serializers.PrimaryKeyRelatedField(
        queryset=Employee.objects.filter(
            user__role__name=Role.Name.MANAGER,
        )
    )

    def validate(self, data):
        start_date = data["start_date"]
        end_date = data["end_date"]
        total_days = data["total_days"]
        leave_type = data["leave_type"]
        approver = data["approver"]

        if end_date < start_date:
            raise serializers.ValidationError(
                "EndDate cannot be earlier than StartDate."
            )

        calculated_days = (end_date - start_date).days + 1
        if calculated_days <= total_days:
            raise serializers.ValidationError(
                {
                    "TotalDays": (
                        f"TotalDays must be less or equal to the number of days between start and end date."
                    )
                }
            )

        employee = self.context["employee"]

        if approver.department_id != employee.department_id:
            raise serializers.ValidationError(
                {"approver": "The approver must belong to your department."}
            )

        used_days = (
            LeaveRequest.objects.filter(
                employee=employee,
                leave_type=leave_type,
                start_date__year=start_date.year,
                decision__status__in=[
                    RequestDecision.Status.PENDING,
                    RequestDecision.Status.APPROVED,
                ],
            ).aggregate(total=Sum("total_days"))["total"]
            or 0
        )

        remaining_days = leave_type.permitted_days_per_year - used_days
        if total_days > remaining_days:
            raise serializers.ValidationError(
                {
                    "TotalDays": (
                        f"You only have {remaining_days} days remaining "
                        f"for {leave_type.name}."
                    )
                }
            )

        return data

    @transaction.atomic
    def create(self, validated_data):
        employee = self.context["employee"]

        leave_request = LeaveRequest.objects.create(
            employee=employee,
            leave_type=validated_data["leave_type"],
            start_date=validated_data["start_date"],
            end_date=validated_data["end_date"],
            total_days=validated_data["total_days"],
            reason=validated_data["reason"],
        )

        RequestDecision.objects.create(
            leave_request=leave_request,
            approver=validated_data["approver"],
            status=RequestDecision.Status.PENDING,
        )

        return leave_request


class LeaveRequestDetailSerializer(serializers.ModelSerializer):
    leave_type = LeaveTypeSerializer(read_only=True)
    decision = RequestDecisionDetailSerializer(read_only=True)

    class Meta:
        model = LeaveRequest
        fields = (
            "id",
            "leave_type",
            "start_date",
            "end_date",
            "total_days",
            "reason",
            "decision",
        )
        read_only_fields = fields


class MakeRequestDecisionSerializer(serializers.Serializer):
    RequestDecisionId = serializers.IntegerField(min_value=1)
    status = serializers.ChoiceField(
        choices=(
            (RequestDecision.Status.PENDING, "Pending"),
            (RequestDecision.Status.APPROVED, "Approved"),
            (RequestDecision.Status.REJECTED, "Rejected"),
        )
    )
    comment = serializers.CharField(
        allow_blank=True,
        trim_whitespace=False,
    )
