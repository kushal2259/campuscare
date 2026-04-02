import os
import re

# 1. Dashboard (Student) search replacements
dashboard_dir = r'c:\campuscare\dashboard\templates'
dashboard_search_replacement = '''<form class="search-bar" method="GET" action="{% url 'track_complaints' %}">
                <i class="fas fa-search"></i>
                <input type="text" name="search" placeholder="Search complaints or ID..." />
                <button type="submit" style="display:none;"></button>
            </form>'''

for file in os.listdir(dashboard_dir):
    if file.endswith('.html'):
        path = os.path.join(dashboard_dir, file)
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Regex to match the typical search bar in student dashboards:
        # <div class="search-bar">
        #     <i class="fas fa-search"></i>
        #     <input type="text" placeholder="..." />
        # </div>
        
        new_content = re.sub(
            r'<div class="search-bar">\s*<i class="fas fa-search"></i>\s*<input type="text" placeholder="[^"]*" ?/?>\s*</div>',
            dashboard_search_replacement,
            content,
            flags=re.DOTALL
        )
        if new_content != content:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(new_content)

# 2. Portal (Admin) search replacements
portal_dir = r'c:\campuscare\portal\template'
portal_search_replacement = '''<form class="search-bar" method="GET" action="{% url 'complaints' %}">
                <i class="fas fa-search"></i>
                <input type="text" name="search" placeholder="Search complaints, users, or teams..." />
                <button type="submit" style="display:none;"></button>
            </form>'''

for file in os.listdir(portal_dir):
    if file.endswith('.html'):
        path = os.path.join(portal_dir, file)
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        new_content = re.sub(
            r'<div class="search-bar">\s*<i class="fas fa-search"></i>\s*<input type="text" placeholder="[^"]*" ?/?>\s*</div>',
            portal_search_replacement,
            content,
            flags=re.DOTALL
        )
        if new_content != content:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(new_content)
