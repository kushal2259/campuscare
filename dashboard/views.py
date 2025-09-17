from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login 
from .models import Complaint, Review, CustomUser
from django.db.models import Avg
from django.shortcuts import get_object_or_404
from dashboard.models import Notification, Complaint, Users
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

# DASHBOARD

def dashboard(request):
    complaints = Complaint.objects.all().order_by('-submitted_at')[:5]  # Get the last 5 complaints
    total_complaints = Complaint.objects.count()
    ai_accuracy = 85  # Example static accuracy score
    
    context = {
        'complaints': complaints,
        'total_complaints': total_complaints,
        'ai_accuracy': ai_accuracy,
    }
     
    return render(request, 'AI_student.html', context)


def new_complaint(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        category = request.POST.get("category")
        priority = request.POST.get("priority")
        location_building = request.POST.get("building")
        location_floor = request.POST.get("location_floor")
        location_additional = request.POST.get("location_additional")
        student_name = request.POST.get("student_name")
        student_id = request.POST.get("student_id")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        anonymous = request.POST.get("anonymous") == "on"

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
    complaint = get_object_or_404(Complaint, id=complaint_id)
    context = {
        'complaint': complaint,
        'active_page': 'my_complaints'
    }
    return render(request, 'View_complaint.html', context)

def update_complaint(request, complaint_id):
    complaint = get_object_or_404(Complaint, id=complaint_id)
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

    return render(request, 'student_login.html')

def student_portal(request):
    if request.method == 'POST':
        if 'login_email' in request.POST:
            # Handle login
            email = request.POST.get('login_email')
            password = request.POST.get('login_password')
            remember = request.POST.get('remember')

            try:
                user = Users.objects.get(email=email)
                if user.password == password:
                    request.session['user_id'] = user.user_id
                    request.session['user_name'] = user.name
                    if not remember:
                        request.session.set_expiry(0)
                    messages.success(request, "Login successful!")
                    return redirect('dashboard')  # Change this to your dashboard view name
                else:
                    messages.error(request, "Invalid password!")
            except Users.DoesNotExist:
                messages.error(request, "User not found!")

        elif 'signup_name' in request.POST:
            # Handle signup
            name = request.POST.get('signup_name')
            user_id = request.POST.get('signup_userid')
            email = request.POST.get('signup_email')
            password = request.POST.get('signup_password')

            if Users.objects.filter(email=email).exists():
                messages.error(request, "Email already registered!")
            else:
                user = Users.objects.create(
                    name=name,
                    email=email,
                    password=password,
                    is_admin=0
                )
                messages.success(request, "Account created successfully! Please login.")
                return redirect('student_portal')

    return render(request, 'student_portal.html')

def statistics_view(request):
    # Example dummy data
    
    data = {
        'users_count': 100,
        'complaints_count': 50,
    }
    return render(request, 'statistics.html', data)


def notifications_view(request):
    if request.user.is_authenticated:
        # Get all notifications for the user without ordering
        notifications = Notification.objects.filter(user=request.user)
    else:
        notifications = []  # No notifications for anonymous users

    return render(request, 'notification.html', {'notifications': notifications})

def settings_view(request):
    user = request.user

    context = {
        'user': user
    }
    return render(request, 'settings.html', context)

def settings_view(request):
    user = request.user
    if request.method == 'POST':
        user.first_name = request.POST.get('firstName')
        user.last_name = request.POST.get('lastName')
        user.email = request.POST.get('email')
        user.save()

        profile = user.profile
        profile.phone = request.POST.get('phone')
        profile.department = request.POST.get('department')
        profile.save()

        return redirect('settings')

    return render(request, 'setting.html', {'user': user})

def ai_assistant_view(request):
    return render(request, 'ai_assistant.html', {})

def track_complaints(request):
    user = request.user
    status_filter = request.GET.get('status', 'all')
    search_query = request.GET.get('search', '')

    
    if status_filter != 'all':
        complaints = complaints.filter(status__iexact=status_filter)
    if search_query:
        complaints = complaints.filter(title__icontains=search_query) | complaints.filter(ticket_id__icontains=search_query)

    return render(request, 'track.html', {'track': track_complaints})