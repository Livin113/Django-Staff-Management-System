from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Employee, Department, Role
from datetime import datetime
from django.db.models import Q

# Create your views here.
def index(request):
    return render(request,"index.html")
def all_emp(request):
    employees = Employee.objects.all()
    context={
        "emps":employees,
    }
    print(context)
    return render(request,"all_emp.html",context)

def add_emp(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        salary = request.POST.get("salary")
        bonus = request.POST.get("bonus")
        phone = request.POST.get("phone")
        dept_id = request.POST.get("dept")
        role_id = request.POST.get("role")

        # ---- Basic Validation ----
        if not all([first_name, last_name, salary, bonus, phone, dept_id, role_id]):
            return HttpResponse("All fields are required.")

        try:
            salary = int(salary)
            bonus = int(bonus)
            phone = int(phone)
        except ValueError:
            return HttpResponse("Salary, Bonus and Phone must be numbers.")

        if salary <= 0:
            return HttpResponse("Salary must be greater than zero.")

        # ---- Foreign Key Validation ----
        try:
            dept = Department.objects.get(id=dept_id)
            role = Role.objects.get(id=role_id)
        except Department.DoesNotExist:
            return HttpResponse("Department does not exist.")
        except Role.DoesNotExist:
            return HttpResponse("Role does not exist.")

        # ---- Create Employee ----
        Employee.objects.create(
            first_name=first_name,
            last_name=last_name,
            salary=salary,
            bonus=bonus,
            phone=phone,
            dept=dept,
            role=role
        )

        return redirect("all_emp")

    context = {
        "departments": Department.objects.all(),
        "roles": Role.objects.all(),
    }
    return render(request, "add_emp.html", context)
def del_emp(request):
    if request.method == "POST":
        emp_id = request.POST.get("emp_id")

        if not emp_id:
            return HttpResponse("Employee ID is required.")

        try:
            employee = Employee.objects.get(id=emp_id)
            employee.delete()
            return redirect("all_emp")
        except Employee.DoesNotExist:
            return HttpResponse("Employee not found.")

    return render(request, "del_emp.html")
# staff/views.py

from django.db.models import Q


def filter_emp(request):
    employees = Employee.objects.all()

    dept = request.GET.get("dept")
    role = request.GET.get("role")
    min_salary = request.GET.get("min_salary")
    max_salary = request.GET.get("max_salary")

    if dept:
        employees = employees.filter(dept__id=dept)

    if role:
        employees = employees.filter(role__id=role)

    if min_salary:
        try:
            employees = employees.filter(salary__gte=int(min_salary))
        except ValueError:
            return HttpResponse("Invalid minimum salary.")

    if max_salary:
        try:
            employees = employees.filter(salary__lte=int(max_salary))
        except ValueError:
            return HttpResponse("Invalid maximum salary.")

    context = {
        "emps": employees
    }

    return render(request, "all_emp.html", context)