from django.contrib import admin
from .models import Student

# Register your models here.
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display=('id','first_name','middle_name','last_name','gender','dob','age','email','address','is_active','created_at','updated_at')
    search_field=('id','first_name','middle_name','last_name','gender','dob','age','email','address','is_active')
    list_filter=('gender','age','is_active')
# admin.site.register(Student )