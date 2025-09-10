from django.urls import path
from .views import*


urlpatterns = [
    path('',homepage,name="homepage"),
    path('student_details',student_details,name="student_details"),
    path('add_student/',add_student,name="add_student"),
    path('update_student/<int:id>',update,name="update_student"),
    path('delete_data/<int:id>',delete,name="delete_data"),
]
