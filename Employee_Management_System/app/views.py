

from django.shortcuts import get_object_or_404, render
from .models import Employee
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect



# Create your views here.
def registration(request):
    return render(request,'employee_registration.html')

def adminlogin(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('dashboard')

    return render(request, 'admin_login.html')

def admindashboard(request):
    return render(request,'admin_dashboard.html')


def addemployee(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        department = request.POST.get('department')
        salary = request.POST.get('salary')
        email = request.POST.get('email')
        password = request.POST.get('password')

        Employee.objects.create(
            name=name,
            department=department,
            salary=salary,
            email=email,
            password=password
        )

        return redirect('viewemployee')

    return render(request, 'addemp.html')



def viewemployee(request):

    employees = Employee.objects.all()

    context = {
        'employees': employees
    }

    return render(request, 'viewemp.html', context)



def updateemployee(request, id):

    employee = Employee.objects.get(id=id)

    if request.method == 'POST':

        employee.name = request.POST.get('name')
        employee.department = request.POST.get('department')
        employee.salary = request.POST.get('salary')
        employee.email = request.POST.get('email')
        employee.password = request.POST.get('password')

        employee.save()

        return redirect('viewemployee')

    context = {
        'employee': employee
    }

    return render(request, 'updemp.html', context)



def deleteemployee(request, id):
    employee = get_object_or_404(Employee, id=id)

    if request.method == 'POST':
        employee.delete()
        return redirect('viewemployee')

    return render(request, 'dltemp.html', {'employee': employee})



def searchemployee(request):

    employees = []

    if request.method == 'POST':

        search = request.POST.get('search')

        employees = Employee.objects.filter(
            name__icontains=search
        )

    context = {
        'employees': employees
    }

    return render(request, 'srchemp.html', context)


def loginpage(request):
    return render(request, 'login.html')


def userlogin(request):

    if request.method == 'POST':

        email = request.POST.get('email')
        password = request.POST.get('password')

        try:

            employee = Employee.objects.get(
                email=email,
                password=password
            )

            if employee.is_blocked:
                return render(
                    request,
                    'user_login.html',
                    {'error': 'Your account has been blocked by Admin'}
                )

            request.session['employee_id'] = employee.id

            return redirect('userdashboard')

        except Employee.DoesNotExist:

            return render(
                request,
                'user_login.html',
                {'error': 'Invalid Email or Password'}
            )

    return render(request, 'user_login.html')

def userdashboard(request):

    employee = Employee.objects.get(
        id=request.session['employee_id']
    )

    return render(
        request,
        'user_dashboard.html',
        {'employee': employee}
    )

def logoutuser(request):

    request.session.flush()

    return redirect('loginpage')

def blockemployee(request, id):

    employee = get_object_or_404(Employee, id=id)

    employee.is_blocked = True
    employee.save()

    return redirect('viewemployee')
def unblockemployee(request, id):

    employee = get_object_or_404(Employee, id=id)

    employee.is_blocked = False
    employee.save()

    return redirect('viewemployee')