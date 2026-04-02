import os
import re

# 1. Add forgot_password_view to views
path_views = r'c:\campuscare\dashboard\views.py'
with open(path_views, 'r', encoding='utf-8') as f:
    content = f.read()

if 'def forgot_password_view' not in content:
    with open(path_views, 'a', encoding='utf-8') as f:
        f.write('\n\ndef forgot_password_view(request):\n    return render(request, "forgot_password.html")\n')

# 2. Add forgot_password.html
path_html = r'c:\campuscare\dashboard\templates\forgot_password.html'
forgot_content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Forgot Password | CampusCare</title>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="/static/student.css">
</head>
<body style="display: flex; justify-content: center; align-items: center; min-height: 100vh; background: #f4f6f9; margin: 0; font-family: 'Poppins', sans-serif;">
    <div style="background: white; padding: 40px; border-radius: 12px; box-shadow: 0 10px 30px rgba(0,0,0,0.1); text-align: center; max-width: 400px;">
        <h2 style="color: #2b3a4a; margin-top: 0;">Reset Password</h2>
        <p style="color: #666; font-size: 14px; margin-bottom: 25px;">Please contact your system administrator or IT Support department directly to reset your credentials. Self-service resets are currently disabled.</p>
        <a href="{% url 'login' %}" style="display: inline-block; padding: 10px 20px; background: #5a75ce; color: white; text-decoration: none; border-radius: 6px; font-weight: 500;">Return to Login</a>
    </div>
</body>
</html>'''
with open(path_html, 'w', encoding='utf-8') as f:
    f.write(forgot_content)

# 3. Replace href="#" in login.html and student_login.html
for file_name in ['login.html', 'student_login.html', 'student_portal.html']:
    path_login = os.path.join(r'c:\campuscare\dashboard\templates', file_name)
    if os.path.exists(path_login):
        with open(path_login, 'r', encoding='utf-8') as f:
            log_content = f.read()
        
        # Replace Forgot Password links
        log_content = log_content.replace('href="#" class="forgot-password"', 'href="{% url \'forgot_password\' %}" class="forgot-password"')
        log_content = log_content.replace('href="#"', 'href="{% url \'forgot_password\' %}"')
        
        # If there are manual # buttons mapping to login
        log_content = log_content.replace('href="{% url \'forgot_password\' %}" id="goto-signup"', 'href="#" id="goto-signup"')
        log_content = log_content.replace('href="{% url \'forgot_password\' %}" id="goto-login"', 'href="#" id="goto-login"')
        
        with open(path_login, 'w', encoding='utf-8') as f:
            f.write(log_content)
