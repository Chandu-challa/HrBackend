from rest_framework import generics, status
from rest_framework.response import Response
from .models import Attendance
from .serializers import AttendanceSerializer
from employees.models import Employee
from django.shortcuts import get_object_or_404

class AttendanceListCreateView(generics.ListCreateAPIView):
    """
    List all attendance records or create/update attendance for an employee.
    """
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer

    def create(self, request, *args, **kwargs):
        # Get employee by ID (integer PK from frontend)
        employee_pk = request.data.get('employee')
        date = request.data.get('date')  # "YYYY-MM-DD"
        status_value = request.data.get('status')

        if not employee_pk or not date or not status_value:
            return Response(
                {"error": "employee, date, and status are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Validate employee exists
        employee = get_object_or_404(Employee, employeeId=employee_pk)

        # Create or update attendance for same employee & date
        attendance, created = Attendance.objects.update_or_create(
            employee=employee,
            date=date,
            defaults={"status": status_value}
        )

        serializer = self.get_serializer(attendance)
        if created:
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.data, status=status.HTTP_200_OK)


class AttendanceByEmployeeView(generics.ListAPIView):
    """
    List all attendance records for a specific employee by employeeId (string like E001)
    """
    serializer_class = AttendanceSerializer

    def get_queryset(self):
        employee_id = self.kwargs['employeeId']  # frontend sends "E001"
        return Attendance.objects.filter(employee__employeeId=employee_id).order_by('-date')
