from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('employeeId', 'full_name', 'email', 'department')
    search_fields = ('employeeId', 'full_name', 'email')
