from django.urls import path
from . import views

urlpatterns = [
    path("c_ai_draft/", views.ai_draft_response_api, name="ai_draft_response"),
    path("c_admin/", views.admin_view, name="admin"),
    path("complaints/", views.complaint_list, name="complaints"),
    path("complaints/<str:complaint_id>/", views.admin_view_complaint, name="admin_view_complaint"),
    path("c_analytics/", views.admin_analytics_view, name="admin_analytics"),
    path("c_teams/", views.admin_teams_view, name="admin_teams"),
    path("c_settings/", views.admin_settings_view, name="admin_settings"),
    path("c_notifications/", views.admin_notifications_view, name="admin_notifications"),
    path("c_messages/", views.admin_messages_view, name="admin_messages"),
]