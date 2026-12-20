from django.db import transaction

from .models import Employee, Role, User


@transaction.atomic
def register_employee(*, email, password, first_name, last_name, department):
    employee_role = Role.objects.get(name=Role.Name.EMPLOYEE)

    user = User.objects.create_user(
        email=email,
        password=password,
        role=employee_role,
    )
    Employee.objects.create(
        user=user,
        first_name=first_name,
        last_name=last_name,
        department=department,
    )
    return user