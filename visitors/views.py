from io import BytesIO
import base64
import qrcode
from datetime import timedelta

from django.db.models import Count, Q
from django.utils import timezone
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect, render

from .forms import VisitorForm
from .models import Visitor


# --------------------------
# Home Page
# --------------------------
def home(request):
    return render(request, "home.html")


# --------------------------
# Dashboard (Added for new UI)
# --------------------------
@login_required
def dashboard(request):
    today = timezone.now().date()
    
    total_visitors = Visitor.objects.count()
    today_visitors = Visitor.objects.filter(visit_date=today).count()
    
    pending_visitors = Visitor.objects.filter(status='Pending').count()
    approved_visitors = Visitor.objects.filter(status='Approved').count()
    rejected_visitors = Visitor.objects.filter(status='Rejected').count()
    
    recent_visitors = Visitor.objects.order_by('-id')[:5]

    context = {
        'total_visitors': total_visitors,
        'today_visitors': today_visitors,
        'pending_visitors': pending_visitors,
        'approved_visitors': approved_visitors,
        'rejected_visitors': rejected_visitors,
        # Duplicated for Chart.js context ease
        'pending': pending_visitors,
        'approved': approved_visitors,
        'rejected': rejected_visitors,
        'recent_visitors': recent_visitors,
    }
    return render(request, 'dashboard.html', context)


# --------------------------
# Register Visitor
# --------------------------
def register_visitor(request):
    if request.method == "POST":
        form = VisitorForm(request.POST, request.FILES)
        if form.is_valid():
            visitor = form.save()
            messages.success(request, "Visitor Registered Successfully.")
            return redirect("visitor_list")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = VisitorForm()

    return render(request, "register.html", {"form": form})


# --------------------------
# Visitor List + Search
# --------------------------
@login_required
def visitor_list(request):
    query = request.GET.get("q")
    if query:
        visitors = Visitor.objects.filter(
            Q(name__icontains=query)
            | Q(email__icontains=query)
            | Q(phone__icontains=query)
            | Q(aadhar_number__icontains=query)
            | Q(pan_number__icontains=query)
            | Q(purpose__icontains=query)
            | Q(whom_to_meet__icontains=query)
        ).order_by('-id')
    else:
        visitors = Visitor.objects.all().order_by('-id')

    return render(
        request,
        "visitor_list.html",
        {
            "visitors": visitors,
            "query": query,
        },
    )


# --------------------------
# Visitor Detail
# --------------------------
@login_required
def visitor_detail(request, id):
    visitor = get_object_or_404(Visitor, id=id)
    return render(request, "visitor_detail.html", {"visitor": visitor})


# --------------------------
# Update Visitor
# --------------------------
@login_required
def update_visitor(request, id):
    visitor = get_object_or_404(Visitor, id=id)
    if request.method == "POST":
        form = VisitorForm(request.POST, request.FILES, instance=visitor)
        if form.is_valid():
            form.save()
            messages.success(request, "Visitor Updated Successfully.")
            return redirect("visitor_list")
    else:
        form = VisitorForm(instance=visitor)

    return render(request, "update_visitor.html", {"form": form})


# --------------------------
# Delete Visitor
# --------------------------
@login_required
def delete_visitor(request, id):
    visitor = get_object_or_404(Visitor, id=id)
    if request.method == "POST":
        visitor.delete()
        messages.success(request, "Visitor Deleted Successfully.")
        return redirect("visitor_list")

    return render(request, "delete_visitor.html", {"visitor": visitor})


# --------------------------
# Approve Visitor
# --------------------------
@login_required
def approve_visitor(request, id):
    visitor = get_object_or_404(Visitor, id=id)
    visitor.status = "Approved"
    visitor.save()

    try:
        send_mail(
            subject="Visitor Request Approved",
            message=f"""
Hello {visitor.name},
Your visitor request has been APPROVED.
Visit Date : {visitor.visit_date}
Host : {visitor.whom_to_meet}
Purpose : {visitor.purpose}
Thank You.
""",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[visitor.email],
            fail_silently=True,
        )
    except Exception:
        pass

    messages.success(request, "Visitor Approved Successfully.")
    return redirect("visitor_list")


# --------------------------
# Reject Visitor
# --------------------------
@login_required
def reject_visitor(request, id):
    visitor = get_object_or_404(Visitor, id=id)
    visitor.status = "Rejected"
    visitor.save()

    try:
        send_mail(
            subject="Visitor Request Rejected",
            message=f"""
Hello {visitor.name},
Sorry. Your visitor request has been REJECTED.
Please contact the office for more information.
Thank You.
""",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[visitor.email],
            fail_silently=True,
        )
    except Exception:
        pass

    messages.success(request, "Visitor Rejected Successfully.")
    return redirect("visitor_list")


# --------------------------
# Check In
# --------------------------
@login_required
def check_in_visitor(request, id):
    visitor = get_object_or_404(Visitor, id=id)
    visitor.check_in = timezone.now()
    visitor.current_status = "Inside"
    visitor.save()
    messages.success(request, "Visitor Checked In Successfully.")
    return redirect("visitor_list")


# --------------------------
# Check Out (Added duration logic)
# --------------------------
@login_required
def check_out_visitor(request, id):
    visitor = get_object_or_404(Visitor, id=id)
    visitor.check_out = timezone.now()
    visitor.current_status = "Exited"
    
    # Calculate duration for the frontend table
    if visitor.check_in and visitor.check_out:
        duration_seconds = (visitor.check_out - visitor.check_in).total_seconds()
        hours = int(duration_seconds // 3600)
        minutes = int((duration_seconds % 3600) // 60)
        visitor.duration = f"{hours}h {minutes}m"
        
    visitor.save()
    messages.success(request, "Visitor Checked Out Successfully.")
    return redirect("visitor_list")


# --------------------------
# Visitor Pass
# --------------------------
@login_required
def visitor_pass(request, id):
    visitor = get_object_or_404(Visitor, id=id)

    if visitor.status != "Approved":
        messages.error(request, "Visitor is not approved yet.")
        return redirect("visitor_list")

    qr_data = f"""
Visitor ID : {visitor.id}
Name : {visitor.name}
Host : {visitor.whom_to_meet}
Purpose : {visitor.purpose}
Visit Date : {visitor.visit_date}
Visitor Code : {getattr(visitor, 'visitor_code', 'N/A')}
"""
    qr = qrcode.make(qr_data)
    buffer = BytesIO()
    qr.save(buffer, format="PNG")
    qr_code = base64.b64encode(buffer.getvalue()).decode()

    return render(
        request,
        "visitors/visitor_pass.html",
        {
            "visitor": visitor,
            "qr_code": qr_code,
        },
    )


# --------------------------
# Visitor Report
# --------------------------
@login_required
def visitor_report(request):
    today = timezone.now().date()
    today_visitors = Visitor.objects.filter(visit_date=today)
    
    approved = Visitor.objects.filter(status="Approved")
    pending = Visitor.objects.filter(status="Pending")
    rejected = Visitor.objects.filter(status="Rejected")

    context = {
        "today_visitors": today_visitors,
        "approved": approved,
        "pending": pending,
        "rejected": rejected,
    }
    return render(request, "visitor_report.html", context)


# --------------------------
# Advanced Analytics
# --------------------------
@login_required
def analytics(request):
    # Renders the advanced Chart.js dashboard we built
    return render(request, "analytics.html")