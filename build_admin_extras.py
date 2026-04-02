import os
import re

path = r'c:\campuscare\portal\template\admin.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Base template splitting
parts = content.split('<div class="dashboard">')
header = parts[0]

messages_body = '''<div class="dashboard">
            <div class="page-header">
                <h2>Admin Messaging Center</h2>
            </div>
            <div class="card" style="padding: 40px; text-align: center; color: var(--gray);">
                <i class="fas fa-envelope-open-text" style="font-size: 48px; margin-bottom: 15px; color: var(--primary);"></i>
                <h3 style="margin-bottom: 10px; color: var(--dark);">No Active Messages</h3>
                <p>Your cross-department communications will appear here.</p>
            </div>
        </div>
    </div>
</body>
</html>'''

notifications_body = '''<div class="dashboard">
            <div class="page-header">
                <h2>System Notifications</h2>
            </div>
            <div class="card" style="padding: 40px; text-align: center; color: var(--gray);">
                <i class="fas fa-bell-slash" style="font-size: 48px; margin-bottom: 15px; color: var(--warning);"></i>
                <h3 style="margin-bottom: 10px; color: var(--dark);">All Caught Up</h3>
                <p>You have no pending system alerts to review right now.</p>
            </div>
        </div>
    </div>
</body>
</html>'''

for file_name, body in [('admin_messages.html', messages_body), ('admin_notifications.html', notifications_body)]:
    with open(os.path.join(r'c:\campuscare\portal\template', file_name), 'w', encoding='utf-8') as f:
        f.write(header + body)
