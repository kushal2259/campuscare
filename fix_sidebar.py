import os

files = [
    'admin.html', 'dashboard.html', 'complaint.html', 
    'admin_view_complaint.html', 'analytics.html', 
    'teams.html', 'admin_settings.html'
]

for f_name in files:
    path = os.path.join(r'c:\campuscare\portal\template', f_name)
    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # We look for the exact string where the extra div is:
        #           </div>
        #         </div>
        # 
        #         <div class="user-profile">
        # And replace it with:
        #           </div>
        # 
        #         <div class="user-profile">
        
        target_str = '          </div>\n        </div>\n\n        <div class="user-profile">'
        replacement = '          </div>\n\n        <div class="user-profile">'
        
        new_content = content.replace(target_str, replacement)
        
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new_content)
