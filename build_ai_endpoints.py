import os

# 1. Update dashboard/views.py for Dup Detect, Priority Override, and URL inclusion
dash_views_path = r'c:\campuscare\dashboard\views.py'
with open(dash_views_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Add standard import
if 'from ai_utils import detect_duplicate, categorize_priority' not in content:
    content = 'from ai_utils import detect_duplicate, categorize_priority\n' + content

# Inject check_duplicate endpoint
ai_endpoint = '''
def check_duplicate_api(request):
    if request.method == "POST":
        description = request.POST.get("description", "")
        if len(description) < 20:
            return JsonResponse({"duplicate": False})
            
        recent_complaints = Complaint.objects.order_by('-submitted_at')[:20]
        recent_text = "\\n".join([f"{i+1}. Title: {c.title} | Desc: {c.description}" for i, c in enumerate(recent_complaints)])
        
        is_dup, match_title = detect_duplicate(description, recent_text)
        return JsonResponse({"duplicate": is_dup, "match_title": match_title})
    return JsonResponse({"error": "Invalid request"}, status=400)
'''
if 'def check_duplicate_api' not in content:
    content += ai_endpoint

# Override Priority in new_complaint
if 'def new_complaint(request):' in content:
    # Find the Complaint.objects.create block
    # Modify it to use AI Priority
    import re
    create_block = re.search(r'Complaint\.objects\.create\([^)]+\)', content)
    if create_block:
        ai_priority_injection = '''
        # AI PRIORITY OVERRIDE
        ai_severity = categorize_priority(description)
        new_priority = ai_severity if ai_severity else request.POST.get("priority", "Medium")
        
        Complaint.objects.create(
            title=title,
            description=description,
            student_name=student_name,
            student_id=student_id,
            email=email,
            phone=phone,
            anonymous=anonymous,
            priority=new_priority,
        )'''
        # Fallback manual string replacement since regex can be finicky on large blocks
        old_create = '''        Complaint.objects.create(
            title=title,
            description=description,
            student_name=student_name,
            student_id=student_id,
            email=email,
            phone=phone,
            anonymous=anonymous,
        )'''
        if old_create in content:
            content = content.replace(old_create, ai_priority_injection)

with open(dash_views_path, 'w', encoding='utf-8') as f:
    f.write(content)


# 2. Update dashboard/urls.py for the new endpoint
dash_urls_path = r'c:\campuscare\dashboard\urls.py'
with open(dash_urls_path, 'r', encoding='utf-8') as f:
    urls_content = f.read()
if 'check_duplicate_api' not in urls_content:
    urls_content = urls_content.replace('urlpatterns = [', 'urlpatterns = [\n    path("ai/check_duplicate/", views.check_duplicate_api, name="check_duplicate_api"),')
    with open(dash_urls_path, 'w', encoding='utf-8') as f:
        f.write(urls_content)


# 3. Update portal/views.py for Draft Admin Reply
portal_views_path = r'c:\campuscare\portal\views.py'
with open(portal_views_path, 'r', encoding='utf-8') as f:
    p_content = f.read()

if 'from ai_utils import draft_admin_reply' not in p_content:
    p_content = 'from ai_utils import draft_admin_reply\nfrom django.http import JsonResponse\n' + p_content

draft_endpoint = '''
def ai_draft_response_api(request):
    if request.method == "POST":
        complaint_id = request.POST.get("complaint_id")
        from dashboard.models import Complaint
        complaint = Complaint.objects.filter(id=complaint_id).first()
        if complaint:
            draft = draft_admin_reply(complaint.student_name, complaint.title, complaint.description)
            return JsonResponse({"draft": draft})
    return JsonResponse({"error": "Drafting failed"}, status=400)
'''
if 'def ai_draft_response_api' not in p_content:
    p_content += draft_endpoint

with open(portal_views_path, 'w', encoding='utf-8') as f:
    f.write(p_content)


# 4. Update portal/urls.py for draft endpoint
portal_urls_path = r'c:\campuscare\portal\urls.py'
with open(portal_urls_path, 'r', encoding='utf-8') as f:
    p_urls_content = f.read()
if 'ai_draft_response_api' not in p_urls_content:
    p_urls_content = p_urls_content.replace('urlpatterns = [', 'urlpatterns = [\n    path("c_ai_draft/", views.ai_draft_response_api, name="ai_draft_response"),')
    with open(portal_urls_path, 'w', encoding='utf-8') as f:
        f.write(p_urls_content)
