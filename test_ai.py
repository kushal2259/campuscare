import os
import sys

# Setup Django Environment
sys.path.append(r'c:\campuscare')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campuscare.settings')
import django
django.setup()

from ai_utils import call_gemini, draft_admin_reply

print("Testing direct Google Gemini Request:")
resp = draft_admin_reply("John Doe", "WiFi is broken", "The wifi has been dead for 3 hours in the science block.")
print(resp)
