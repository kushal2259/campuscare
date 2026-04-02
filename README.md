# CampusCare: AI-Powered Infrastructure Management System

CampusCare is a state-of-the-art management portal designed to streamline and automate the reporting of campus infrastructure issues, maintenance requests, and facilities management using advanced Artificial Intelligence.

## 🚀 Key Features

### 🏢 Student Portal
- **Smart Complaint Submission**: Real-time validation and AI-assisted categorization.
- **Dynamic Dashboard**: Personalized view of recent complaints, stats, and AI-driven success forecasts.
- **Universal Tracking**: Real-time progress monitoring with animated status bars and status-based filtering.
- **AI Assistant**: A dedicated bot to help students frame complaints and check status.
- **Media Support**: Ability to attach evidence/photos to complaints.

### 🛡️ Admin Dashboard
- **Central Intelligence**: Comprehensive overview of all campus issues with priority-based sorting.
- **Visual Analytics**: Interactive bar charts (Priority Distribution) and Heatmaps (Location Density) powered by Matplotlib.
- **Bulk Management**: Fast status updates and ticket assignment.
- **Advanced Triage**: Smart filters to identify critical issues across buildings and floors.

### ✨ AI & Smart Features (Gemini Integration)
- **Duplicate Detection**: Real-time AI analysis that notifies students if a similar issue was recently reported, preventing duplicate clutter.
- **Auto-Priority Triage**: AI analyzes the urgency of the description (detecting keywords like "fire", "leak", "safety") and automatically elevates the priority level.
- **Smart Reply Drafter**: One-click AI response generation for admins to send professional, empathetic updates to students.
- **Predictive Analytics**: Forecasting resolution times and success rates based on historical data patterns.

## 🛠️ Technology Stack
- **Backend**: Python 3.10+, Django 4.x
- **Frontend**: Modern HTML5, Vanilla CSS3 (Custom Design System), JavaScript (ES6+)
- **Database**: MySQL (via XAMPP) or SQLite for development
- **AI Engine**: Google Gemini 2.5 Flash / Pro REST API
- **Analytics**: Matplotlib, NumPy (Vector Calculus & Gradient Analysis)
- **Email**: Django SMTP Integration (Gmail Relay)

## 📐 Mathematical Models Used
- **Gradient Analysis**: Measures the rate of change of complaints across different floors to identify localized issues.
- **Divergence Analysis**: Identifies building-wide systemic failures vs. isolated room issues.
- **Optimal Point Calculation**: Uses vector averages to determine the "Center of Gravity" for active complaints, helping facilities teams deploy resources efficiently.

## 📋 Installation & Setup

1. **Clone the Repository**:
   ```bash
   git clone <repository-url>
   cd campuscare
   ```

2. **Install Dependencies**:
   ```bash
   pip install django matplotlib numpy requests
   ```

3. **Database Setup**:
   - Start XAMPP (Apache & MySQL).
   - Create a database named `campuscare`.
   - Update `settings.py` with your credentials.
   - Run migrations: `python manage.py migrate`

4. **Environment Configuration**:
   - Add your `GEMINI_API_KEY` to `settings.py`.
   - Configure SMTP `EMAIL_HOST_USER` and `EMAIL_HOST_PASSWORD` for live notifications.

5. **Run the Server**:
   ```bash
   python manage.py runserver
   ```

---

