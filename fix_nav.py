import os
import re

files = [
    'admin.html', 'dashboard.html', 'complaint.html', 
    'admin_view_complaint.html', 'analytics.html', 
    'teams.html', 'admin_settings.html'
]

new_nav = '''<div class="nav-menu">
              <a href="{% url 'admin' %}" class="nav-item {% if active_page == 'admin' %}active{% endif %}">
                  <i class="fas fa-home"></i>
                  <span>Dashboard</span>
              </a>

              <a href="{% url 'complaints' %}" class="nav-item {% if active_page == 'complaints' %}active{% endif %}">
                  <i class="fas fa-tasks"></i>
                  <span>Complaints</span>
              </a>

              <a href="{% url 'admin_analytics' %}" class="nav-item {% if active_page == 'analytics' %}active{% endif %}">
                  <i class="fas fa-chart-bar"></i>
                  <span>Analytics</span>
              </a>

              <a href="{% url 'admin_teams' %}" class="nav-item {% if active_page == 'teams' %}active{% endif %}">
                  <i class="fas fa-users"></i>
                  <span>Team</span>
              </a>

              <a href="{% url 'admin_settings' %}" class="nav-item {% if active_page == 'settings' %}active{% endif %}">
                  <i class="fas fa-cog"></i>
                  <span>Settings</span>
              </a>
          </div>'''

for f_name in files:
    path = os.path.join(r'c:\campuscare\portal\template', f_name)
    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace the <div class="nav-menu"> block
        new_content = re.sub(r'<div class="nav-menu">.*?</div>', new_nav, content, flags=re.DOTALL)
        
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new_content)
