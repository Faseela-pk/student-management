from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from .models import *
from .forms import *

# Create your views here.

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')  # redirect to dashboard after login
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('login')

def dashboard(request):
    return render(request, 'dashboard.html')

def student_list(request):
    students = Student.objects.all()
    return render(request, 'students.html',{'students':students})

def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'add_student.html', {'form': form})
    

def edit_student(request,id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(instance=student)
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES, instance = student)
        if form.is_valid():
            form.save()
            return redirect('student_list')

        return render(request, 'update_student.html', {'form':form , 'student':student})
    
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')    


def user_list(request):
    users = CustomUser.objects.all()
    return render(request, 'list_users.html', {'users': users})

def add_user(request):
    if request.method == 'POST':
        form = CustomUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('user_list')
    else:
        form = CustomUserForm()
    return render(request, 'add_user.html', {'form': form})


def edit_user(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    if request.method == 'POST':
        form = CustomUserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('user_list')
    else:
        form = CustomUserForm(instance=user)
    return render(request, 'add_user.html', {'form': form})

def delete_user(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    user.delete()
    return redirect('user_list')


def list_staff(request):
    staff_list = Staff.objects.all()
    return render(request, 'list_staff.html', {'staff_list': staff_list})

def add_staff(request):
    if request.method == 'POST':
        user_id = request.POST.get('user')
        department_id = request.POST.get('department')
        qualification = request.POST.get('qualification')

        user_obj = CustomUser.objects.get(id=user_id)
        department_obj = Department.objects.get(id=department_id)

        if Staff.objects.filter(user=user_obj).exists():
            messages.error(request, "Staff with this User already exists.")
            # **Return to the same page instead of returning None**
            return redirect('add_staff')  # or render(request, 'add_staff.html', context)
        else:
            Staff.objects.create(
                user=user_obj,
                department=department_obj,
                qualification=qualification
            )
            messages.success(request, "Staff added successfully.")
            return redirect('list_staff')  # go to staff list after successful save

    # If GET request, show form
    users = CustomUser.objects.all()
    departments = Department.objects.all()
    context = {'users': users, 'departments': departments}
    return render(request, 'add_staff.html', context)
        

def edit_staff(request, staff_id):
    staff = get_object_or_404(Staff, id=staff_id)
    if request.method == 'POST':
        form = StaffForm(request.POST, instance=staff)
        if form.is_valid():
            form.save()
            return redirect('staff_list')
    else:
        form = StaffForm(instance=staff)
    return render(request, 'add_staff.html', {'form': form})

def delete_staff(request, staff_id):
    staff = get_object_or_404(Staff, id=staff_id)
    staff.delete()
    return redirect('staff_list')


def add_department(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('department_list')
    else:
        form = DepartmentForm()
    return render(request, 'add_department.html', {'form': form})


def department_list(request):
    departments = Department.objects.all()
    return render(request, 'department_list.html', {'departments': departments})

def delete_department(request, department_id):
    department = get_object_or_404(Department, id=department_id)
    department.delete()
    return redirect('department_list')
