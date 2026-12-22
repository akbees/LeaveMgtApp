"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from accounts.views import DepartmentListView, LogoutView, RegisterEmployeeView
from leaves.views import (
    LeaveTypeListView,
    ManagerListView,
    LeaveRequestListView,
    CreateLeaveRequestView,
    LeaveRequestDetailView,
    RequestDecisionView,
)

urlpatterns = [
    path(
        # to access admin site
        "api/admin/",
        admin.site.urls,
    ),
    path(
        # to register as employee
        "api/auth/register/",
        RegisterEmployeeView.as_view(),
        name="register",
    ),
    path(
        # for employee and manager login
        "api/auth/login/",
        TokenObtainPairView.as_view(),
        name="token_obtain_pair",
    ),
    path(
        # for refresh token
        "api/auth/refresh/",
        TokenRefreshView.as_view(),
        name="token_refresh",
    ),
    path(
        # to blacklist JWT token
        "api/auth/logout/",
        LogoutView.as_view(),
        name="logout",
    ),
    path(
        # to get list of departments
        "api/departments/",
        DepartmentListView.as_view(),
        name="department-list",
    ),
    path(
        # to get list of leave types
        "api/leave-types/",
        LeaveTypeListView.as_view(),
        name="leave-type-list",
    ),
    path(
        # to get list of managers
        "api/managers/",
        ManagerListView.as_view(),
        name="manager-list",
    ),
    path(
        # for employee to make leave request
        "api/new-leave-request/",
        CreateLeaveRequestView.as_view(),
        name="leave-request-list",
    ),
    path(
        # to get list of leave request
        # manager get list of leave request by department
        # employee get list of their leave request
        "api/leave-requests/",
        LeaveRequestListView.as_view(),
        name="leave-request-list",
    ),
    path(
        # get leave request detail
        "api/leave-request/<int:leave_request_id>/",
        LeaveRequestDetailView.as_view(),
        name="leave-request-detail",
    ),
    path(
        # manager making decision on pending request
        "api/make-decision/",
        RequestDecisionView.as_view(),
        name="request-decision",
    ),
]
