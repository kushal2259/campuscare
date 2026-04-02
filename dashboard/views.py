from django.http import JsonResponse
from ai_utils import detect_duplicate, categorize_priority
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login 
from .models import Complaint, Review, CustomUser
from django.db.models import Avg
from django.shortcuts import get_object_or_404
from dashboard.models import Notification, Complaint, Users
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .optimization import optimize
from collections import Counter
import os
import numpy as np
import matplotlib.pyplot as plt
from collections import Counter
from django.conf import settings

from .optimization import optimize
from .models import Complaint

# DASHBOARD
def get_priority(description):
    description = description.lower()

    # 🔴 HIGH PRIORITY (urgent / dangerous issues)
    high_keywords = [
        "fire", "smoke", "electric", "short circuit", "spark",
        "water leak", "leakage", "pipe burst", "flood",
        "gas leak", "explosion",
        "ceiling collapse", "crack", "broken ceiling",
        "lift stuck", "elevator stuck",
        "no electricity", "power failure",
        "server down", "system crash",
        "urgent", "danger", "emergency"
    ]

    # 🟡 MEDIUM PRIORITY (affecting usability)
    medium_keywords = [
        "not working", "issue", "problem", "slow",
        "wifi slow", "internet issue", "network problem",
        "fan not working", "ac not working",
        "computer not working", "printer issue",
        "water not coming", "low pressure",
        "dirty", "unclean", "maintenance needed",
        "delay", "pending", "not responding"
    ]

    # 🟢 LOW PRIORITY (minor inconvenience)
    low_keywords = [
        "suggestion", "request", "improve",
        "cleaning", "light flicker",
        "small issue", "minor problem",
        "ui issue", "design issue"
    ]

    if any(word in description for word in high_keywords):
        return "high"
    elif any(word in description for word in medium_keywords):
        return "medium"
    elif any(word in description for word in low_keywords):
        return "low"
    else:
        return "medium"  # default (safe choice)
    
def dashboard(request):
    status_filter = request.GET.get('status', 'all')
    
    complaints = Complaint.objects.all().order_by('-submitted_at')
    
    if status_filter != 'all':
        complaints = complaints.filter(status__iexact=status_filter)
        
    # Get last 5 for "Recent Complaints"
    recent_complaints = complaints[:5]
    total_complaints = Complaint.objects.count()

    # 🔥 Generate Graphs
    generate_priority_graph()
    generate_heatmap()

    # 📐 Vector Calculus Features
    optimized_value = optimize()
    gradient_data = gradient_analysis()
    divergence_data = divergence_analysis()
    optimal_point = optimal_location()

    # 📊 Real Accuracy
    resolved = Complaint.objects.filter(status='resolved').count()
    total = Complaint.objects.count()
    accuracy = (resolved / total * 100) if total > 0 else 0

    # 📍 Hotspot Data (existing)
    from collections import Counter
    locations = Complaint.objects.values_list('location_building', flat=True)
    hotspots = dict(Counter(locations))

    # 📦 Context
    context = {
        'complaints': recent_complaints,
        'total_complaints': total_complaints,
        'optimized_value': optimized_value,
        'accuracy': round(accuracy, 2),
        'hotspots': hotspots,
        'active_status': status_filter,

        # 🔥 NEW DATA
        'gradient_data': gradient_data,
        'divergence_data': divergence_data,
        'optimal_point': optimal_point,
    }

    return render(request, 'AI_student.html', context)

def new_complaint(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        category = request.POST.get("category")
        priority = get_priority(description)

# Assign severity score
        if priority == "high":
            severity_score = 3
        elif priority == "medium":
            severity_score = 2
        else:
            severity_score = 1
        location_building = request.POST.get("building")
        location_floor = request.POST.get("location_floor")
        location_additional = request.POST.get("location_additional")
        student_name = request.POST.get("student_name")
        student_id = request.POST.get("student_id")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        anonymous = request.POST.get("anonymous") == "on"
        
        # AI Priority Engine Override
        try:
            ai_priority = categorize_priority(description)
            if ai_priority:
                priority = ai_priority.lower()
        except Exception:
            pass

        Complaint.objects.create(
            title=title,
            description=description,
            category=category,
            priority=priority,
            location_building=location_building,
            location_floor=location_floor,
            location_additional=location_additional,
            student_name=student_name,
            student_id=student_id,
            email=email,
            phone=phone,
            anonymous=anonymous,
        )
        return redirect("my_complaints")

    return render(request, "New_Complaint.html")


def my_complaints(request):
    complaints = Complaint.objects.all().order_by("-submitted_at")
    return render(request, "my_complaint.html", {"complaints": complaints})

# REVIEW VIEW
def review_view(request):
    if request.method == 'POST':
        complaint_id = request.POST.get('complaint_id')
        rating = request.POST.get('rating')
        text = request.POST.get('text')

        if complaint_id and rating:
            complaint = Complaint.objects.get(id=complaint_id)
            Review.objects.create(
                complaint=complaint,
                user=request.user,
                rating=int(rating),
                text=text
            )
            return redirect('review')  # redirect after POST

    # Handle GET request or if POST data is incomplete
    complaints = Complaint.objects.filter(status='resolved')
    recent_reviews = Review.objects.order_by('-created_at')[:5]

    context = {
        'complaints': complaints,
        'recent_reviews': recent_reviews,
    }
    return render(request, 'review.html', context)

    # Show complaints for dropdown
    


def view_complaint(request, complaint_id):
    complaint = get_object_or_404(Complaint, complaint_id=complaint_id)
    context = {
        'complaint': complaint,
        'active_page': 'my_complaints'
    }
    return render(request, 'View_complaint.html', context)

def update_complaint(request, complaint_id):
    complaint = get_object_or_404(Complaint, complaint_id=complaint_id)
    if request.method == 'POST':
        complaint.status = request.POST.get('status', complaint.status)
        complaint.save()
        messages.success(request, "Complaint updated successfully!")
        return redirect('my_complaints')
    context = {
        'complaint': complaint,
        'active_page': 'my_complaints'
    }
    return render(request, 'Update_complaint.html', context)

def student_login(request):
    print("View accessed")  # Debugging

    if request.method == 'POST':
        print("POST data received")  # Debugging
        username = request.POST.get('username')
        password = request.POST.get('password')
        remember = request.POST.get('remember')

        print(f"Username: {username}, Password: {password}, Remember: {remember}")  # Debugging

        try:
            user = Users.objects.get(email=username)
            if user.password == password:
                print("User authenticated")  # Debugging
                request.session['user_id'] = user.user_id
                request.session['user_name'] = user.name

                if not remember:
                    request.session.set_expiry(0)
                messages.success(request, "Login successful!")
                return redirect('dashboard')  # Or actual URL name
            else:
                print("Invalid password")  # Debugging
                messages.error(request, "Invalid password!")
        except Users.DoesNotExist:
            print("User not found")  # Debugging
            messages.error(request, "User does not exist!")

    return render(request, 'student_portal.html')

def student_portal(request):
    if request.method == 'POST':
        if 'login_email' in request.POST:
            # Handle login
            email = request.POST.get('login_email')
            password = request.POST.get('login_password')
            remember = request.POST.get('remember')

            user_obj = CustomUser.objects.filter(email=email).first()
            if user_obj:
                user = authenticate(request, username=user_obj.username, password=password)
                if user is not None:
                    login(request, user)
                    if not remember:
                        request.session.set_expiry(0)
                    messages.success(request, "Login successful!")
                    
                    if user.is_staff or user.is_superuser:
                        return redirect('admin')
                    else:
                        return redirect('dashboard')
            messages.error(request, "Invalid email or password!")

        elif 'signup_name' in request.POST:
            # Handle signup
            name = request.POST.get('signup_name')
            user_id = request.POST.get('signup_userid')
            email = request.POST.get('signup_email')
            password = request.POST.get('signup_password')

            if CustomUser.objects.filter(email=email).exists() or CustomUser.objects.filter(username=user_id).exists():
                messages.error(request, "Email or Student ID already registered!")
            else:
                first_name = name.split()[0] if name else ""
                last_name = " ".join(name.split()[1:]) if name and len(name.split()) > 1 else ""
                
                user = CustomUser.objects.create_user(
                    username=user_id,
                    email=email,
                    password=password,
                    first_name=first_name,
                    last_name=last_name
                )
                messages.success(request, "Account created successfully! Please login.")
                return redirect('student_portal')

    return render(request, 'student_portal.html')

from datetime import timedelta
from django.utils import timezone
import json
from django.db.models import Count

def statistics_view(request):
    if not request.user.is_authenticated:
        return redirect('student_login')
    
    # Query ONLY the current user's complaints
    base_qs = Complaint.objects.filter(student_id=request.user.username) | Complaint.objects.filter(email=request.user.email)
    
    # Timeframe filtering
    time_filter = request.GET.get('timeframe', 'all')
    custom_date = request.GET.get('custom_date', '')
    
    now = timezone.now()
    if custom_date:
        # e.g., '2023-10-31'
        base_qs = base_qs.filter(submitted_at__date=custom_date)
    elif time_filter == '24hr':
        base_qs = base_qs.filter(submitted_at__gte=now - timedelta(days=1))
    elif time_filter == 'yesterday':
        base_qs = base_qs.filter(submitted_at__date=(now - timedelta(days=1)).date())
    elif time_filter == 'today':
        base_qs = base_qs.filter(submitted_at__date=now.date())
    elif time_filter == 'before2':
        base_qs = base_qs.filter(submitted_at__date=(now - timedelta(days=2)).date())
    elif time_filter == 'before3':
        base_qs = base_qs.filter(submitted_at__date=(now - timedelta(days=3)).date())
    
    total_complaints = base_qs.count()
    pending_complaints = base_qs.filter(status__in=['pending', 'new', 'open', 'in_progress', 'in-progress']).count()
    resolved_complaints = base_qs.filter(status__in=['resolved', 'closed']).count()
    
    resolution_rate = 0
    if total_complaints > 0:
        resolution_rate = int((resolved_complaints / total_complaints) * 100)

    # Categories for chart
    cat_counts = base_qs.values('category').annotate(count=Count('id'))
    category_labels = [c['category'].replace('_', ' ').capitalize() if c['category'] else 'Unknown' for c in cat_counts]
    category_data = [c['count'] for c in cat_counts]

    # Status distribution for chart
    status_counts = base_qs.values('status').annotate(count=Count('id'))
    status_labels = [s['status'].replace('_', ' ').capitalize() if s['status'] else 'Unknown' for s in status_counts]
    status_data = [s['count'] for s in status_counts]

    context = {
        'total_complaints': total_complaints,
        'pending_complaints': pending_complaints,
        'resolved_complaints': resolved_complaints,
        'resolution_rate': resolution_rate,
        'category_labels': json.dumps(category_labels),
        'category_data': json.dumps(category_data),
        'status_labels': json.dumps(status_labels),
        'status_data': json.dumps(status_data),
        'current_filter': time_filter,
        'custom_date': custom_date
    }
    return render(request, 'statistics.html', context)


def notifications_view(request):
    if request.user.is_authenticated:
        # Get all notifications for the user without ordering
        notifications = Notification.objects.filter(user=request.user)
    else:
        notifications = []  # No notifications for anonymous users

    return render(request, 'notification.html', {'notifications': notifications})

def settings_view(request):
    user = request.user
    if request.method == 'POST':
        user.first_name = request.POST.get('firstName')
        user.last_name = request.POST.get('lastName')
        user.email = request.POST.get('email')
        
        # Save department and phone number directly on CustomUser
        user.department = request.POST.get('department', user.department)
        user.phone_number = request.POST.get('phone', user.phone_number)
        
        user.save()
        messages.success(request, "Settings updated successfully.")
        return redirect('settings')

    return render(request, 'setting.html', {'user': user})

def ai_assistant_view(request):
    return render(request, 'ai_assistant.html', {})

def track_complaints(request):
    user = request.user
    status_filter = request.GET.get('status', 'all')
    search_query = request.GET.get('search', '')

    complaints = Complaint.objects.all().order_by('-submitted_at')
    
    if status_filter != 'all':
        complaints = complaints.filter(status__iexact=status_filter)
    if search_query:
        # Assuming ticket string search falls back on id or title
        complaints = complaints.filter(title__icontains=search_query)

    return render(request, 'track.html', {'complaints': complaints})


def generate_priority_graph():
    priorities = Complaint.objects.values_list('priority', flat=True)

    data = {
        'low': 0,
        'medium': 0,
        'high': 0
    }

    for p in priorities:
        data[p] += 1

    # ✅ Ensure media folder exists
    media_path = os.path.join(settings.BASE_DIR, 'media')
    if not os.path.exists(media_path):
        os.makedirs(media_path)

    file_path = os.path.join(media_path, 'priority_graph.png')

    plt.figure()
    plt.bar(data.keys(), data.values())
    plt.xlabel("Priority")
    plt.ylabel("Number of Complaints")
    plt.title("Complaint Distribution")

    plt.savefig(file_path)
    plt.close()

# 🔥 HEATMAP (VECTOR DENSITY)
def generate_heatmap():
    complaints = Complaint.objects.all()

    coords = []

    building_map = {}
    floor_map = {}

    b_index = 0
    f_index = 0

    for c in complaints:
        b = c.location_building
        f = c.location_floor

        # ✅ Only take valid pairs
        if b and f:

            if b not in building_map:
                building_map[b] = b_index
                b_index += 1

            if f not in floor_map:
                floor_map[f] = f_index
                f_index += 1

            coords.append((building_map[b], floor_map[f]))

    # ❌ If no valid data → stop
    if not coords:
        return

    # ✅ Split properly
    x = [c[0] for c in coords]
    y = [c[1] for c in coords]

    import numpy as np
    import matplotlib.pyplot as plt
    import os
    from django.conf import settings

    heatmap, _, _ = np.histogram2d(x, y, bins=5)

    media_path = os.path.join(settings.BASE_DIR, 'media')
    if not os.path.exists(media_path):
        os.makedirs(media_path)

    file_path = os.path.join(media_path, 'heatmap.png')

    plt.figure()
    plt.imshow(heatmap, cmap='hot', interpolation='nearest')
    plt.title("Complaint Heatmap")
    plt.colorbar()

    plt.savefig(file_path)
    plt.close()

# 📐 GRADIENT ANALYSIS
def gradient_analysis():
    complaints = Complaint.objects.all()

    floor_count = {}

    for c in complaints:
        floor = c.location_floor
        if floor:
            floor_count[floor] = floor_count.get(floor, 0) + 1

    sorted_floors = sorted(floor_count.items())

    gradients = []
    for i in range(len(sorted_floors)-1):
        diff = sorted_floors[i+1][1] - sorted_floors[i][1]
        gradients.append(diff)

    return gradients


# 📐 DIVERGENCE ANALYSIS
def divergence_analysis():
    complaints = Complaint.objects.all()

    building_count = {}

    for c in complaints:
        b = c.location_building
        if b:
            building_count[b] = building_count.get(b, 0) + 1

    return building_count


# 📍 OPTIMAL LOCATION (CENTER OF COMPLAINTS)
def optimal_location():
    complaints = Complaint.objects.all()

    coords = []

    for c in complaints:
        try:
            x = int(str(c.location_building)[-1])
            y = int(str(c.location_floor)[-1])
            coords.append((x, y))
        except:
            continue

    if not coords:
        return (0, 0)

    avg_x = sum([c[0] for c in coords]) / len(coords)
    avg_y = sum([c[1] for c in coords]) / len(coords)

    return (round(avg_x, 2), round(avg_y, 2))

def forgot_password_view(request):
    return render(request, "forgot_password.html")

def check_duplicate_api(request):
    if request.method == "POST":
        description = request.POST.get("description", "")
        if len(description) < 20:
            return JsonResponse({"duplicate": False})
            
        recent_complaints = Complaint.objects.order_by('-submitted_at')[:20]
        recent_text = "\n".join([f"{i+1}. Title: {c.title} | Desc: {c.description}" for i, c in enumerate(recent_complaints)])
        
        is_dup, match_title = detect_duplicate(description, recent_text)
        return JsonResponse({"duplicate": is_dup, "match_title": match_title})
    return JsonResponse({"error": "Invalid request"}, status=400)
