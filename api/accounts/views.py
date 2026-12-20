from rest_framework import status, serializers
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken

from .serializers import RegisterEmployeeSerializer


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
                "data": {
                    "message": "Employee registered successfully.",
                    "employee": {
                        "id": user.pk,
                        "email": user.email,
                        "first_name": employee.first_name,
                        "last_name": employee.last_name,
                        "department": employee.department_id,
                        "role": user.role.name,
                    },
                }
            },
            status=status.HTTP_201_CREATED,
        )


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def validate_refresh(self, value):
        try:
            token = RefreshToken(value)
        except TokenError as exc:
            raise serializers.ValidationError(
                "The refresh token is invalid, expired, or already revoked."
            ) from exc

        authenticated_user = self.context["request"].user
        if str(token.get("user_id")) != str(authenticated_user.pk):
            raise serializers.ValidationError(
                "This refresh token does not belong to the authenticated user."
            )

        return token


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
            {"data": {"message": "Logout successful."}},
            status=status.HTTP_200_OK,
        )
