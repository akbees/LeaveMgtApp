from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Department

from .serializers import RegisterEmployeeSerializer, LogoutSerializer


class DepartmentListView(APIView):
    permission_classes = (AllowAny,)
    authentication_classes = ()

    def get(self, request):
        departments = Department.objects.order_by("name")

        return Response(
            {
                "departments": [
                    {"id": department.pk, "name": department.name}
                    for department in departments
                ]
            }
        )


class RegisterEmployeeView(APIView):
    permission_classes = (AllowAny,)
    authentication_classes = ()

    def post(self, request):
        serializer = RegisterEmployeeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        employee = user.employee

        return Response(
            {
                "message": "Employee registered successfully.",
                "employee": {
                    "id": user.pk,
                    "email": user.email,
                    "first_name": employee.first_name,
                    "last_name": employee.last_name,
                    "department": employee.department_id,
                    "role": user.role.name,
                },
            },
            status=status.HTTP_201_CREATED,
        )


class LogoutView(APIView):
    permission_classes = (IsAuthenticated,)

    def post(self, request):
        serializer = LogoutSerializer(
            data=request.data,
            context={"request": request},
        )
        serializer.is_valid(raise_exception=True)
        serializer.validated_data["refresh"].blacklist()

        return Response(
            {"message": "Logout successful."},
            status=status.HTTP_200_OK,
        )
