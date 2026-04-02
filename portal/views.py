from ai_utils import draft_admin_reply
from django.core.mail import send_mail
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Complaint
from django.contrib.auth import get_user_model
User = get_user_model()
from portal.models import Complaint as PortalComplaint
from dashboard.models import Complaint as DashboardComplaint
from dashboard.models import Users as student_login
from django.contrib import messages
from dashboard.models import Notification


# Create your views here.

User = get_user_model()

from django.db.models import Count
import json

def admin_view(request):
    dashboard_complaints = DashboardComplaint.objects.all()
    total_complaints = dashboard_complaints.count()
    
    pending_complaints = dashboard_complaints.filter(status__in=['pending', 'new', 'open']).count()
    resolved_complaints = dashboard_complaints.filter(status__in=['resolved', 'closed']).count()

    # Calculate categories
    cat_counts = dashboard_complaints.values('category').annotate(count=Count('id'))
    category_labels = [c['category'].replace('_', ' ').capitalize() if c['category'] else 'Unknown' for c in cat_counts]
    category_data = [c['count'] for c in cat_counts]

    # Calculate priorities
    pri_counts = dashboard_complaints.values('priority').annotate(count=Count('id'))
    priority_labels = [p['priority'].capitalize() if p['priority'] else 'Unknown' for p in pri_counts]
    priority_data = [p['count'] for p in pri_counts]

    context = {
        "total_complaints": total_complaints,
        "pending_complaints": pending_complaints,
        "resolved_complaints": resolved_complaints,
        "category_labels": json.dumps(category_labels),
        "category_data": json.dumps(category_data),
        "priority_labels": json.dumps(priority_labels),
        "priority_data": json.dumps(priority_data)
    }
    return render(request, "admin.html", context)

def complaint_list(request):
    
    portal_complaints = PortalComplaint.objects.all()
    
    
    dashboard_complaints = DashboardComplaint.objects.all()
    
    
    from itertools import chain
    all_complaints = sorted(
        chain(portal_complaints, dashboard_complaints),
        key=lambda x: getattr(x, 'created_at', getattr(x, 'submitted_at', None)),
        reverse=True
    )
    
    users = User.objects.all()
    
    return render(request, "complaint.html", {
        "complaints": all_complaints,
        "users": users,
    })

def c_complaint(request):
    complaints = Complaint.objects.all().select_related("assigned_to")
    users = User.objects.all()

    return render(request, "complaint.html", {   # ✅ corrected filename
        "complaints": complaints,
        "users": users,
    })

def all_complaints(request):
    complaints = Complaint.objects.all().order_by("-submitted_at")
    return render(request, "complaint.html", {"complaints": complaints})

from django.core.exceptions import ValidationError

def admin_view_complaint(request, complaint_id):
    # If the complaint_id looks like a UUID, we check DashboardComplaint. 
    # Otherwise, it must be the integer ID of a PortalComplaint.
    try:
        if len(str(complaint_id)) > 10:  # UUIDs are 36 chars
            complaint = DashboardComplaint.objects.get(complaint_id=complaint_id)
            is_dashboard = True
        else:
            complaint = get_object_or_404(PortalComplaint, id=complaint_id)
            is_dashboard = False
    except (DashboardComplaint.DoesNotExist, ValueError, ValidationError):
        complaint = get_object_or_404(PortalComplaint, id=complaint_id)
        is_dashboard = False

    if request.method == 'POST':
        admin_response = request.POST.get('admin_response')
        status = request.POST.get('status')

        if admin_response and is_dashboard:
            complaint.admin_response = admin_response

        if status:
            complaint.status = status

        complaint.save()

        # Notification for user & SMTP Email Dispatch
        if status == 'resolved' and is_dashboard and complaint.email:
            user = User.objects.filter(email=complaint.email).first()
            if user:
                # Create a notification for the user internally
                Notification.objects.create(
                    user=user,
                    title="Complaint Resolved",
                    description=f"Your complaint '{complaint.title}' has been resolved by the admin. Response: {admin_response}",
                    notif_type="system"
                )
                
            # Dispatch Live SMTP Email to Student
            try:
                subject = f"CampusCare Support: Ticket #{str(complaint.complaint_id)[:8]} Resolved"
                student_name = getattr(complaint, 'student_name', 'Student')
                
                body = f"""Dear {student_name},

This is an automated message from CampusCare regarding your ticket "{complaint.title}".

Your issue has just been marked as RESOLVED by our administration team. 

Admin Response:
"{admin_response}"

Thank you for reporting this issue and helping keep our campus safe and operational!

Best regards,
CampusCare Systems Team
"""
                send_mail(
                    subject,
                    body,
                    settings.DEFAULT_FROM_EMAIL,
                    [complaint.email],
                    fail_silently=True,  # Crucial to prevent site crashing if SMTP fails
                )
            except Exception as e:
                print(f"SMTP Dispatch Error: {e}")

        messages.success(request, "Complaint updated successfully.")
        return redirect('complaints')
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Complaint
from django.contrib.auth import get_user_model
User = get_user_model()
from portal.models import Complaint as PortalComplaint
from dashboard.models import Complaint as DashboardComplaint
from dashboard.models import Users as student_login
from django.contrib import messages
from dashboard.models import Notification


# Create your views here.

User = get_user_model()

from django.db.models import Count
import json

def admin_view(request):
    dashboard_complaints = DashboardComplaint.objects.all()
    total_complaints = dashboard_complaints.count()
    
    pending_complaints = dashboard_complaints.filter(status__in=['pending', 'new', 'open']).count()
    resolved_complaints = dashboard_complaints.filter(status__in=['resolved', 'closed']).count()

    # Calculate categories
    cat_counts = dashboard_complaints.values('category').annotate(count=Count('id'))
    category_labels = [c['category'].replace('_', ' ').capitalize() if c['category'] else 'Unknown' for c in cat_counts]
    category_data = [c['count'] for c in cat_counts]

    # Calculate priorities
    pri_counts = dashboard_complaints.values('priority').annotate(count=Count('id'))
    priority_labels = [p['priority'].capitalize() if p['priority'] else 'Unknown' for p in pri_counts]
    priority_data = [p['count'] for p in pri_counts]

    context = {
        "total_complaints": total_complaints,
        "pending_complaints": pending_complaints,
        "resolved_complaints": resolved_complaints,
        "category_labels": json.dumps(category_labels),
        "category_data": json.dumps(category_data),
        "priority_labels": json.dumps(priority_labels),
        "priority_data": json.dumps(priority_data)
    }
    return render(request, "admin.html", context)

def complaint_list(request):
    
    portal_complaints = PortalComplaint.objects.all()
    
    
    dashboard_complaints = DashboardComplaint.objects.all()
    
    
    from itertools import chain
    all_complaints = sorted(
        chain(portal_complaints, dashboard_complaints),
        key=lambda x: getattr(x, 'created_at', getattr(x, 'submitted_at', None)),
        reverse=True
    )
    
    users = User.objects.all()
    
    return render(request, "complaint.html", {
        "complaints": all_complaints,
        "users": users,
    })

def c_complaint(request):
    complaints = Complaint.objects.all().select_related("assigned_to")
    users = User.objects.all()

    return render(request, "complaint.html", {   # ✅ corrected filename
        "complaints": complaints,
        "users": users,
    })

def all_complaints(request):
    complaints = Complaint.objects.all().order_by("-submitted_at")
    return render(request, "complaint.html", {"complaints": complaints})

from django.core.exceptions import ValidationError

def admin_view_complaint(request, complaint_id):
    # If the complaint_id looks like a UUID, we check DashboardComplaint. 
    # Otherwise, it must be the integer ID of a PortalComplaint.
    try:
        if len(str(complaint_id)) > 10:  # UUIDs are 36 chars
            complaint = DashboardComplaint.objects.get(complaint_id=complaint_id)
            is_dashboard = True
        else:
            complaint = get_object_or_404(PortalComplaint, id=complaint_id)
            is_dashboard = False
    except (DashboardComplaint.DoesNotExist, ValueError, ValidationError):
        complaint = get_object_or_404(PortalComplaint, id=complaint_id)
        is_dashboard = False

    if request.method == 'POST':
        admin_response = request.POST.get('admin_response')
        status = request.POST.get('status')

        if admin_response and is_dashboard:
            complaint.admin_response = admin_response

        if status:
            complaint.status = status

        complaint.save()

        # Notification for user & SMTP Email Dispatch
        if status == 'resolved' and is_dashboard and complaint.email:
            user = User.objects.filter(email=complaint.email).first()
            if user:
                # Create a notification for the user internally
                Notification.objects.create(
                    user=user,
                    title="Complaint Resolved",
                    description=f"Your complaint '{complaint.title}' has been resolved by the admin. Response: {admin_response}",
                    notif_type="system"
                )
                
            # Dispatch Live SMTP Email to Student
            try:
                subject = f"CampusCare Support: Ticket #{str(complaint.complaint_id)[:8]} Resolved"
                student_name = getattr(complaint, 'student_name', 'Student')
                
                body = f"""Dear {student_name},

This is an automated message from CampusCare regarding your ticket "{complaint.title}".

Your issue has just been marked as RESOLVED by our administration team. 

Admin Response:
"{admin_response}"

Thank you for reporting this issue and helping keep our campus safe and operational!

Best regards,
CampusCare Systems Team
"""
                send_mail(
                    subject,
                    body,
                    settings.DEFAULT_FROM_EMAIL,
                    [complaint.email],
                    fail_silently=True,  # Crucial to prevent site crashing if SMTP fails
                )
            except Exception as e:
                print(f"SMTP Dispatch Error: {e}")

        messages.success(request, "Complaint updated successfully.")
        return redirect('complaints')

    return render(request, 'admin_view_complaint.html', {'complaint': complaint, 'is_dashboard': is_dashboard})



def admin_analytics_view(request):
    dashboard_complaints = DashboardComplaint.objects.all()
    total_complaints = dashboard_complaints.count()
    
    pending_complaints = dashboard_complaints.filter(status__in=['pending', 'new', 'open']).count()
    resolved_complaints = dashboard_complaints.filter(status__in=['resolved', 'closed']).count()

    cat_counts = dashboard_complaints.values('category').annotate(count=Count('id'))
    category_labels = [c['category'].replace('_', ' ').capitalize() if c['category'] else 'Unknown' for c in cat_counts]
    category_data = [c['count'] for c in cat_counts]

    pri_counts = dashboard_complaints.values('priority').annotate(count=Count('id'))
    priority_labels = [p['priority'].capitalize() if p['priority'] else 'Unknown' for p in pri_counts]
    priority_data = [p['count'] for p in pri_counts]

    context = {
        'active_page': 'analytics',
        "total_complaints": total_complaints,
        "pending_complaints": pending_complaints,
        "resolved_complaints": resolved_complaints,
        "category_labels": json.dumps(category_labels),
        "category_data": json.dumps(category_data),
        "priority_labels": json.dumps(priority_labels),
        "priority_data": json.dumps(priority_data)
    }
    return render(request, "analytics.html", context)

def admin_teams_view(request):
    users = User.objects.all().order_by('id')
    return render(request, "teams.html", {'active_page': 'teams', 'users': users})

def admin_settings_view(request):
    user = request.user
    if request.method == 'POST':
        user.first_name = request.POST.get('firstName', user.first_name)
        user.last_name = request.POST.get('lastName', user.last_name)
        user.email = request.POST.get('email', user.email)
        
        user.department = request.POST.get('department', user.department)
        user.phone_number = request.POST.get('phone', user.phone_number)
        
        user.save()
        messages.success(request, "Admin settings updated perfectly.")
        return redirect('admin_settings')

    return render(request, "admin_settings.html", {'active_page': 'settings', 'user': user})

def admin_notifications_view(request):
    return render(request, "admin_notifications.html", {'active_page': 'dashboard'})

def admin_messages_view(request):
    return render(request, "admin_messages.html", {'active_page': 'dashboard'})

def ai_draft_response_api(request):
    if request.method == "POST":
        complaint_id = request.POST.get("complaint_id")
        from dashboard.models import Complaint
        complaint = Complaint.objects.filter(id=complaint_id).first()
        if complaint:
            draft = draft_admin_reply(complaint.student_name, complaint.title, complaint.description)
            return JsonResponse({"draft": draft})
    return JsonResponse({"error": "Drafting failed"}, status=400)
