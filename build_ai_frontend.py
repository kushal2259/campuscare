import os

# 1. Update New_complaint.html with AI Duplicate detection banner and listener
dash_new_path = r'c:\campuscare\dashboard\templates\New_complaint.html'
with open(dash_new_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Add a floating banner div somewhere near the top of the form
banner_html = '''
            <div id="ai-dup-banner" style="display:none; background: #fff3cd; color: #856404; padding: 15px; border-radius: 6px; border: 1px solid #ffeeba; margin-bottom: 20px; font-weight: 500;">
                <i class="fas fa-exclamation-triangle" style="margin-right: 8px;"></i>
                <span id="ai-dup-text">AI Alert: This issue matches an existing complaint!</span>
            </div>
'''
if 'id="ai-dup-banner"' not in content:
    content = content.replace('<form method="POST">', '<form method="POST">\n' + banner_html)

# Add the debounced listener script to the bottom
js_listener = '''
<script>
    let dupTimeout;
    const descField = document.getElementById('description');
    const dupBanner = document.getElementById('ai-dup-banner');
    const dupText = document.getElementById('ai-dup-text');

    if(descField) {
        descField.addEventListener('input', function() {
            clearTimeout(dupTimeout);
            const val = this.value.trim();
            if(val.length > 20) {
                dupTimeout = setTimeout(() => {
                    const formData = new FormData();
                    formData.append('description', val);
                    const csrf = document.querySelector('[name=csrfmiddlewaretoken]').value;
                    
                    fetch("{% url 'check_duplicate_api' %}", {
                        method: 'POST',
                        body: formData,
                        headers: {'X-CSRFToken': csrf}
                    })
                    .then(res => res.json())
                    .then(data => {
                        if(data.duplicate) {
                            dupText.innerText = `AI Alert: Someone recently reported "${data.match_title}"! Please track that ticket or upvote it instead to reduce duplication.`;
                            dupBanner.style.display = 'block';
                        } else {
                            dupBanner.style.display = 'none';
                        }
                    })
                    .catch(err => console.error("AI Error", err));
                }, 1500); // 1.5 second debounce
            } else {
                dupBanner.style.display = 'none';
            }
        });
    }
</script>
'''
if 'dupTimeout' not in content:
    content = content.replace('</body>', js_listener + '\n</body>')

with open(dash_new_path, 'w', encoding='utf-8') as f:
    f.write(content)


# 2. Update portal/template/admin_view_complaint.html with Draft AI button
admin_view_path = r'c:\campuscare\portal\template\admin_view_complaint.html'
with open(admin_view_path, 'r', encoding='utf-8') as f:
    av_content = f.read()

# Add button above the reply textarea
ai_btn = '''
                            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 5px;">
                                <label style="font-weight: 500;">Admin Response</label>
                                <button type="button" id="ai-draft-btn" style="background: linear-gradient(135deg, #a259ff, #6f2bf3); color: white; border: none; padding: 6px 12px; border-radius: 6px; cursor: pointer; font-size: 13px; font-weight: 600; display: flex; align-items: center; gap: 5px; transition: 0.3s; box-shadow: 0 3px 10px rgba(111, 43, 243, 0.3);">
                                    <i class="fas fa-magic"></i> Draft with AI
                                </button>
                            </div>
                            <textarea name="admin_response" id="admin_response" 
'''
if 'id="ai-draft-btn"' not in av_content:
    av_content = av_content.replace('<label>Admin Response</label>\n                            <textarea name="admin_response"', ai_btn)

# Add logic script at the bottom
admin_js = '''
<script>
    document.addEventListener('DOMContentLoaded', function() {
        const draftBtn = document.getElementById('ai-draft-btn');
        const textBox = document.getElementById('admin_response');
        
        if(draftBtn && textBox) {
            draftBtn.addEventListener('click', function() {
                const originalText = draftBtn.innerHTML;
                draftBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Synthesizing...';
                draftBtn.disabled = true;
                
                const formData = new FormData();
                formData.append('complaint_id', '{{ complaint.id }}');
                const csrf = document.querySelector('[name=csrfmiddlewaretoken]').value;
                
                fetch("{% url 'ai_draft_response' %}", {
                    method: 'POST',
                    body: formData,
                    headers: {'X-CSRFToken': csrf}
                })
                .then(res => res.json())
                .then(data => {
                    if(data.draft) {
                        textBox.value = data.draft;
                    } else if (data.error) {
                        alert(data.error);
                    }
                })
                .catch(err => {
                    console.error("AI Generation Error", err);
                    alert("Failed to reach Gemini AI endpoint.");
                })
                .finally(() => {
                    draftBtn.innerHTML = originalText;
                    draftBtn.disabled = false;
                });
            });
        }
    });
</script>
'''
if 'ai-draft-btn' in ai_btn: # ensure it hooks in
    if 'Synthesizing...' not in av_content:
        av_content = av_content.replace('</body>', admin_js + '\n</body>')

with open(admin_view_path, 'w', encoding='utf-8') as f:
    f.write(av_content)
