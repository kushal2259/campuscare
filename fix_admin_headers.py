import os
import re

portal_dir = r'c:\campuscare\portal\template'
replacement_headers = '''            <div class="header-actions">
                <a href="{% url 'admin_notifications' %}" class="icon-btn" style="color: inherit; text-decoration: none;">
                    <i class="fas fa-bell"></i>
                </a>
                <a href="{% url 'admin_messages' %}" class="icon-btn" style="color: inherit; text-decoration: none;">
                    <i class="fas fa-envelope"></i>
                </a>
                <a href="{% url 'admin_settings' %}" class="icon-btn" style="color: inherit; text-decoration: none;">
                    <i class="fas fa-cog"></i>
                </a>
            </div>'''

for file in os.listdir(portal_dir):
    if file.endswith('.html'):
        path = os.path.join(portal_dir, file)
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Regex match the header-actions division
        new_content = re.sub(
            r'<div class="header-actions">.*?</div>.*?</div>.*?</div>',
            replacement_headers,
            content,
            flags=re.DOTALL
        )

        # A safer regex since the structure might have varied formatting:
        # Match <div class="header-actions"> to the 3rd closing </div> or carefully parse.
        # Actually, let's just do a specific string replace:

        original_str = '''<div class="header-actions">
                <div class="icon-btn">
                    <i class="fas fa-bell"></i>
                </div>
                <div class="icon-btn">
                    <i class="fas fa-envelope"></i>
                </div>
                <div class="icon-btn">
                    <i class="fas fa-cog"></i>
                </div>
            </div>'''

        if original_str in content:
            new_content = content.replace(original_str, replacement_headers)
            with open(path, 'w', encoding='utf-8') as f:
                f.write(new_content)
