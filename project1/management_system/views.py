from django.http import HttpResponse
from django.shortcuts import render,redirect
from .models import Student

# Create your views here.
def homepage(request):
    return render (request,"homepage.html")

def student_details(request):
    student_data=Student.objects.all()
    contex={
        "student_data":student_data,
    }
    return render(request,"student.html",contex)

from django.shortcuts import render, redirect
from django.utils import timezone
from .models import Student

def add_student(request):
    if request.method == "POST":
        # Get form data
        first_name = request.POST.get('first_name')
        middle_name = request.POST.get('middle_name')
        last_name = request.POST.get('last_name')
        gender = request.POST.get('gender')
        dob = request.POST.get('dob')
        age = request.POST.get('age')
        address = request.POST.get('address')
        is_active = True if request.POST.get('is_active') == 'on' else False
        
        # Create student record
        Student.objects.create(
            first_name=first_name,
            middle_name=middle_name,
            last_name=last_name,
            gender=gender,
            dob=dob,
            age=age,
            address=address,
            is_active=is_active
            # created_at and updated_at will be auto-set by the model
        )
        return redirect('student_details')
    
    # This should render your student form, not login.html
    return render(request, "login.html")  # Change to your actual form template

def update(request,id):
    student_data=Student.objects.filter(id=id).first()
    if request.method == "POST":
        # Get form data
        first_name = request.POST.get('first_name')
        middle_name = request.POST.get('middle_name')
        last_name = request.POST.get('last_name')
        gender = request.POST.get('gender')
        dob = request.POST.get('dob')
        age = request.POST.get('age')
        address = request.POST.get('address')
        is_active = True if request.POST.get('is_active') == 'on' else False
        student_data.first_name=first_name
        student_data.middle_name=middle_name
        student_data.last_name=last_name
        student_data.gender=gender
        student_data.dob=dob
        student_data.age=age
        student_data.is_active=is_active    
        student_data.save()
        return redirect("student_details")
    contex={
            "student_data":student_data,
        }
    
    # This should render your student form, not login.html
    return render(request, "update.html",contex)  # Change to your actual form template


# def student_model(request):
def delete(request,id):
    delete_data=Student.objects.filter(id=id).first()
    delete_data.delete()
    return redirect("student_details")
