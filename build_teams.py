import os

path = r'c:\campuscare\portal\template\teams.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

replacement_body = '''        <div class="dashboard">
            <div class="page-header">
                <h2>Team Directory</h2>
                <button class="action-btn" onclick="alert('Module locked for testing')"><i class="fas fa-plus-circle"></i> Add Member</button>
            </div>
            
            <div class="table-container">
                <table class="complaints-table">
                    <thead>
                        <tr>
                            <th>User ID</th>
                            <th>Name</th>
                            <th>Email</th>
                            <th>Role</th>
                            <th>Department</th>
                            <th>Joined</th>
                            <th>Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for u in users %}
                        <tr>
                            <td style="color: var(--gray); font-weight: 500;">#{{ u.id }}</td>
                            <td style="font-weight: 500; color: var(--dark);">{{ u.first_name }} {{ u.last_name }}</td>
                            <td>{{ u.email }}</td>
                            <td>
                                <span class="priority-badge {% if u.is_superuser %}priority-high{% elif u.is_staff %}priority-medium{% else %}priority-low{% endif %}">
                                    {% if u.is_superuser %}Admin{% elif u.is_staff %}Staff{% else %}Student{% endif %}
                                </span>
                            </td>
                            <td>{{ u.department|default:"N/A" }}</td>
                            <td>{{ u.date_joined|date:"M d, Y" }}</td>
                            <td>
                                <button class="action-btn js-btn" onclick="alert('Profile expansion locked')"><i class="fas fa-eye"></i></button>
                            </td>
                        </tr>
                        {% empty %}
                        <tr>
                            <td colspan="7" style="text-align: center;">No users found.</td>
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>
        </div>
    </div>
</body>
</html>'''

# We replaced everything from <div class="dashboard"> onwards
import re
new_content = re.sub(r'<div class="dashboard">.*', replacement_body, content, flags=re.DOTALL)

with open(path, 'w', encoding='utf-8') as f:
    f.write(new_content)
