from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Department, Student, Staff

# Custom User admin
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username', 'email', 'user_type', 'is_staff', 'is_superuser']
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('user_type',)}),
    )

# Staff admin
class StaffAdmin(admin.ModelAdmin):
    list_display = ['user', 'department', 'qualification']
    list_filter = ['department']
    search_fields = ['user__username', 'qualification']

# Student admin
class StudentAdmin(admin.ModelAdmin):
    list_display = ['user', 'department', 'phone']
    list_filter = ['department']
    search_fields = ['user__username', 'phone']

# Register models
admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Department)
admin.site.register(Student, StudentAdmin)
admin.site.register(Staff, StaffAdmin)