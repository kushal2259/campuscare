import os

admin_path = r'c:\campuscare\portal\template\admin.html'
with open(admin_path, 'r', encoding='utf-8') as f:
    admin_content = f.read()

# Split based on dashboard
parts = admin_content.split('<div class="dashboard">')
header = parts[0]

body = '''<div class="dashboard">
            <div class="page-header">
                <h2>Page Under Construction</h2>
            </div>
        </div>
    </div>
</body>
</html>
'''

full_content = header + body

for page in ['analytics.html', 'teams.html', 'admin_settings.html']:
    with open(os.path.join(r'c:\campuscare\portal\template', page), 'w', encoding='utf-8') as f:
        f.write(full_content)
