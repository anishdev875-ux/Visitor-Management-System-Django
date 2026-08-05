from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, logout
from django.contrib.auth.decorators import login_required

from .forms import EmployeeRegistrationForm


# Employee Registration
def register(request):
    if request.method == "POST":
        form = EmployeeRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")

    else:
        form = EmployeeRegistrationForm()

    return render(request, "accounts/register.html", {"form": form})


# Employee Login
def employee_login(request):

    if request.method == "POST":

        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():

            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")

            user = authenticate(
                username=username,
                password=password
            )

            if user is not None:
                login(request, user)
                return redirect("dashboard")

    else:
        form = AuthenticationForm()

    return render(request, "accounts/login.html", {"form": form})


# Dashboard
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from visitors.models import Visitor


@login_required
def dashboard(request):

    today = timezone.now().date()

    total_visitors = Visitor.objects.count()

    today_visitors = Visitor.objects.filter(
        visit_date=today
    ).count()

    pending_visitors = Visitor.objects.filter(
        status='Pending'
    ).count()

    approved_visitors = Visitor.objects.filter(
        status='Approved'
    ).count()

    rejected_visitors = Visitor.objects.filter(
        status='Rejected'
    ).count()

    recent_visitors = Visitor.objects.order_by('-created_at')[:5]

    context = {
        "total_visitors": total_visitors,
        "today_visitors": today_visitors,
        "pending_visitors": pending_visitors,
        "approved_visitors": approved_visitors,
        "rejected_visitors": rejected_visitors,
        "recent_visitors": recent_visitors,
        "pending": pending_visitors,
        "approved": approved_visitors,
        "rejected": rejected_visitors,
    }

    return render(request, "accounts/dashboard.html", context)


# Logout
def employee_logout(request):
    logout(request)
    return redirect("employee_login")