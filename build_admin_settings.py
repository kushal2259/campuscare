import os
import re

# We will inject the entire admin profile container directly into admin_settings.html.
path = r'c:\campuscare\portal\template\admin_settings.html'

with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

replacement_body = '''        <div class="dashboard">
            <div class="page-header">
                <h2>System Settings</h2>
            </div>
            
            <div class="settings-container">
                <style>
                    .settings-card { background: #fff; padding: 25px; border-radius: 12px; box-shadow: 0 5px 15px rgba(0,0,0,0.05); }
                    .form-group { margin-bottom: 20px; }
                    .form-group label { display: block; font-weight: 500; margin-bottom: 8px; color: var(--dark); }
                    .form-group input { width: 100%; padding: 12px; border: 1px solid #ddd; border-radius: 8px; font-family: 'Poppins', sans-serif; }
                    .btn-primary { background: var(--primary); color: white; border: none; padding: 10px 20px; border-radius: 6px; cursor: pointer; transition: 0.3s; }
                    .btn-primary:hover { background: #3450d2; }
                </style>
                <div class="settings-card">
                    <h3>Profile Information</h3>
                    <p style="color: #666; margin-bottom: 20px;">Manage your Admin identity and communication lines.</p>
                    
                    {% if messages %}
                        <div class="alert alert-success" style="padding: 10px; background: #d4edda; color: #155724; border-radius: 6px; margin-bottom: 20px;">
                            {% for message in messages %}
                                {{ message }}
                            {% endfor %}
                        </div>
                    {% endif %}

                    <form method="POST" action="{% url 'admin_settings' %}">
                        {% csrf_token %}
                        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
                            <div class="form-group">
                                <label>First Name</label>
                                <input type="text" name="firstName" value="{{ user.first_name }}" required>
                            </div>
                            <div class="form-group">
                                <label>Last Name</label>
                                <input type="text" name="lastName" value="{{ user.last_name }}" required>
                            </div>
                        </div>

                        <div class="form-group">
                            <label>Email Address</label>
                            <input type="email" name="email" value="{{ user.email }}" required readonly style="background: #f4f4f4; cursor: not-allowed;">
                        </div>

                        <div class="form-group">
                            <label>Phone Number</label>
                            <input type="tel" name="phone" value="{{ user.phone_number }}" placeholder="+1 (555) 000-0000">
                        </div>

                        <div class="form-group">
                            <label>Department / Jurisdiction</label>
                            <input type="text" name="department" value="{{ user.department|default:'' }}" placeholder="e.g. IT Support, Housing, Technical">
                        </div>

                        <div style="margin-top: 30px;">
                            <button type="submit" class="btn-primary"><i class="fas fa-save"></i> Save Changes</button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</body>
</html>'''

new_content = re.sub(r'<div class="dashboard">.*', replacement_body, content, flags=re.DOTALL)

with open(path, 'w', encoding='utf-8') as f:
    f.write(new_content)
