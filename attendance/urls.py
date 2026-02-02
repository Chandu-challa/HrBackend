from django.urls import path
from .views import AttendanceListCreateView, AttendanceByEmployeeView

urlpatterns = [
    path('', AttendanceListCreateView.as_view(), name='attendance-create-list'),
    path('<str:employeeId>/', AttendanceByEmployeeView.as_view(), name='attendance-by-employee'),
]
