from django.contrib import admin
from .models import Role, Department, User, Employee

admin.site.register(Role)
admin.site.register(Department)


@admin.register(Employee)
class EmployeeProfile(admin.ModelAdmin):
    list_display = ("id", "first_name", "last_name", "department__name")
    list_filter = ("first_name", "last_name", "department__name")
    search_fields = ("first_name", "last_name", "department__name")
    ordering = ("first_name", "last_name", "department__name")


@admin.register(User)
class User(admin.ModelAdmin):
    list_display = ("id", "email", "role")
    list_filter = ("email", "role")
    search_fields = ("email", "role")
    ordering = ("email", "role")
