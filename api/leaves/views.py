from django.db import transaction
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from accounts.models import Employee, Role
from .models import LeaveType, LeaveRequest, RequestDecision
from .serializers import (
    LeaveTypeSerializer,
    ManagerSerializer,
    EmployeeLeaveRequestListSerializer,
    ManagerLeaveRequestListSerializer,
    CreateLeaveRequestSerializer,
    LeaveRequestDetailSerializer,
    MakeRequestDecisionSerializer,
    EmployeeSummarySerializer,
)
from rest_framework.exceptions import NotFound, PermissionDenied


class LeaveTypeListView(APIView):
    permission_classes = (AllowAny,)

    def get(self, request):
        leave_types = LeaveType.objects.order_by("name")
        serializer = LeaveTypeSerializer(leave_types, many=True)

        return Response(
            {"data": {"leaveTypes": serializer.data}}, status=status.HTTP_200_OK
        )


class ManagerListView(APIView):
    permission_classes = (IsAuthenticated,)

    def get(self, request):
        managers = (
            Employee.objects.filter(
                user__role__name=Role.Name.MANAGER,
                user__is_active=True,
            )
            .select_related("department")
            .order_by("department__name", "first_name", "last_name")
        )
        serializer = ManagerSerializer(managers, many=True)

        return Response(
            {"data": {"managers": serializer.data}},
            status=status.HTTP_200_OK,
        )


class CreateLeaveRequestView(APIView):
    permission_classes = (IsAuthenticated,)

    def post(self, request):
        try:
            employee = Employee.objects.get(user=request.user)
        except Employee.DoesNotExist as exc:
            raise NotFound("Employee profile not found.") from exc

        serializer = CreateLeaveRequestSerializer(
            data=request.data,
            context={
                "request": request,
                "employee": employee,
            },
        )
        serializer.is_valid(raise_exception=True)
        leave_request = serializer.save()

        return Response(
            {
                "data": {
                    "leaveRequest": {
                        "id": leave_request.id,
                        "leaveType": leave_request.leave_type.name,
                        "StartDate": leave_request.start_date,
                        "EndDate": leave_request.end_date,
                        "TotalDays": leave_request.total_days,
                        "Reason": leave_request.reason,
                        "status": "pending",
                    }
                }
            },
            status=status.HTTP_201_CREATED,
        )


class LeaveRequestListView(APIView):
    permission_classes = (IsAuthenticated,)

    def get(self, request):
        try:
            employee = Employee.objects.get(user=request.user)
        except Employee.DoesNotExist as exc:
            raise NotFound("Employee profile not found.") from exc

        requests = LeaveRequest.objects.select_related(
            "leave_type",
            "decision",
            "employee__department",
            "decision__approver__department",
        )

        role = request.user.role.name

        if role == Role.Name.MANAGER:
            requests = requests.filter(decision__approver=employee)
            serializer_class = ManagerLeaveRequestListSerializer

        if role == Role.Name.Employee:
            requests = requests.filter(employee=employee)
            serializer_class = EmployeeLeaveRequestListSerializer

        requests = requests.order_by("-start_date", "-id")
        serializer = serializer_class(requests, many=True)

        return Response(
            {"data": {"leaveRequests": serializer.data}},
            status=status.HTTP_200_OK,
        )


class LeaveRequestDetailView(APIView):
    permission_classes = (IsAuthenticated,)

    def get(self, request, leave_request_id):
        employee = None

        if request.user.role.name in (
            Role.Name.EMPLOYEE,
            Role.Name.MANAGER,
        ):
            try:
                employee = Employee.objects.get(user=request.user)
            except Employee.DoesNotExist as exc:
                raise NotFound("Employee profile not found.") from exc

        leave_requests = LeaveRequest.objects.select_related(
            "leave_type",
            "decision",
            "employee",
            "employee__department",
            "decision__approver",
            "decision__approver__department",
        )

        role = request.user.role.name

        if role == Role.Name.EMPLOYEE:
            leave_requests = leave_requests.filter(employee=employee)
            serializer_class = EmployeeLeaveRequestListSerializer

        if role == Role.Name.MANAGER:
            leave_requests = leave_requests.filter(decision__approver=employee)
            serializer_class = ManagerLeaveRequestListSerializer

        try:
            leave_request = leave_requests.get(id=leave_request_id)
        except LeaveRequest.DoesNotExist as exc:
            raise NotFound("Leave request not found.") from exc

        serializer = LeaveRequestDetailSerializer(leave_request)

        return Response(
            {"data": {"leaveRequest": serializer.data}},
            status=status.HTTP_200_OK,
        )


class RequestDecisionView(APIView):
    permission_classes = (IsAuthenticated,)

    @transaction.atomic
    def post(self, request):
        if request.user.role.name != Role.Name.MANAGER:
            raise PermissionDenied("Only managers can make request decisions.")

        try:
            manager = Employee.objects.get(user=request.user)
        except Employee.DoesNotExist as exc:
            raise NotFound("Manager profile not found.") from exc

        serializer = MakeRequestDecisionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        try:
            decision = RequestDecision.objects.select_related(
                "leave_request__employee",
                "approver",
            ).get(
                pk=data["RequestDecisionId"],
                approver=manager,
            )
        except RequestDecision.DoesNotExist as exc:
            raise NotFound("Assigned request decision not found.") from exc

        if decision.leave_request.employee.department_id != manager.department_id:
            raise PermissionDenied("You can only decide requests from your department.")

        if decision.status != RequestDecision.Status.PENDING:
            raise ValidationError({"status": "This request has already been decided."})

        decision.status = data["status"]
        decision.comments = data["comment"]
        decision.save(update_fields=("status", "comments"))

        return Response(
            {
                "data": {
                    "requestDecision": {
                        "id": decision.id,
                        "status": decision.status,
                        "comments": decision.comments,
                        "approver": EmployeeSummarySerializer(decision.approver).data,
                    }
                }
            },
            status=status.HTTP_200_OK,
        )
