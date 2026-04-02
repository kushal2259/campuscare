from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("ai/check_duplicate/", views.check_duplicate_api, name="check_duplicate_api"),
    path('AI_student/', views.dashboard, name='dashboard'),
    path('My_Complaint/', views.my_complaints, name='my_complaints'),
    path('New_complaint/', views.new_complaint, name='new_complaint'),
    path('complaint/<uuid:complaint_id>/', views.view_complaint, name='view_complaint'),
    path('complaint/<uuid:complaint_id>/update/', views.update_complaint, name='update_complaint'),
    path('student-login/', views.student_login, name='student_login'),
    path('forgot-password/', views.forgot_password_view, name='forgot_password'),
    path('statistics/', views.statistics_view, name='statistics'),
    path('review/', views.review_view, name='review'),
    path('notifications/', views.notifications_view, name='notifications'),
    path('settings/', views.settings_view, name='settings'),
    path('ai-assistant/', views.ai_assistant_view, name='ai_assistant'),
    path('track/', views.track_complaints, name='track_complaints'),
    path("new/", views.new_complaint, name="new_complaint"),
    path('', views.student_portal, name='home'),
    path("my/", views.my_complaints, name="my_complaints"),
    path('student/portal/', views.student_portal, name='student_portal'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)