# Project Report: CampusCare 🏛️
**Project Name:** CampusCare — AI-Driven Campus Support & Complaint Management System
**Prepared For:** Project Presentation / Submission

---

## 🚀 1. Project Overview
CampusCare is a revolutionary, high-end web application designed to streamline student-to-management communications. It leverages cutting-edge Artificial Intelligence (AI) to automate the categorization, prioritization, and resolution of campus-related issues, providing students with a transparent and responsive support environment.

### Core Objectives:
- **Automation**: Drastically reducing manual triage by using AI to categorize and prioritize complaints.
- **Transparency**: Real-time tracking of complaint status for students.
- **Data-Driven Insights**: Providing management with visual analytics (heatmaps, priority trends) to optimize campus facilities.

---

## 📂 2. Key Modules & Features

### A. Student Portal (Dashboard)
- **Interactive Dashboard**: A personalized view for students to see their recent activity and global campus alerts.
- **New Complaint Submission**: Intelligent form that captures details like category, building, and floor.
- **Complaint Tracking**: Detailed status monitoring (New, In Progress, Resolved) with a resolution progress bar.
- **Comprehensive History**: A searchable repository of all past complaints submitted by the student.

### B. AI Engine (Powered by Google Gemini)
- **Automatic Priority Assessment**: AI analyzes the content of a complaint to assign a priority level (High, Medium, Low).
- **Intelligent Categorization**: Detects whether an issue is Technical, Facilities, IT-related, or Management-oriented.
- **Automated Responses**: Generates contextually relevant, professional responses for management to review or auto-send.
- **Contextual AI Chatbot**: A 24/7 assistant that helps students draft better complaints or check status updates.

### C. Advanced Predictive Analytics
- **Priority Distribution Analysis**: Uses vector-based analysis to visualize heavy-risk areas.
- **Complaint Heatmaps**: Geographic/structural visualization of issues across different campus buildings.
- **Gradient & Divergence Analysis**: Mathematical models that identify "spikes" in specific floors or departments.
- **Optimal Resolution Point**: Identifies where management should focus their resources for maximum impact.

---

## 🛠️ 3. Technology Stack (Tech Stack)

### **Backend Framework**
- **Django (Python)**: A high-level Python web framework that ensures rapid development and clean, pragmatic design.

### **Database Management**
- **MySQL / MariaDB**: Used for persistent storage of user accounts, complaint details, and administrative responses. Managed via **XAMPP**.

### **Artificial Intelligence (AI)**
- **Google Generative AI (Gemini 2.5 Flash)**: State-of-the-art Large Language Model (LLM) integrated via API for student support and complaint analysis.

### **Frontend (UI/UX)**
- **HTML5 & CSS3 (Vanilla)**: For a custom-built, premium user interface featuring Glassmorphism, Pill-style tabs, and responsive layouts.
- **JavaScript (ES6+)**: Powers dynamic UI interactions and dashboard animations.
- **Google Fonts (Poppins)** & **FontAwesome**: For modern typography and iconography.

### **Data Visualization & Math**
- **Matplotlib**: For generating high-quality graphs and heatmaps.
- **NumPy**: For performing divergence and gradient calculations on complaint data.

### **Communication**
- **SMTP (smtplib)**: Integrated email notification system to alert students when their complaints are resolved.

---

## 🔄 4. How It Works (Process Flow)
1. **Creation**: A student submits a complaint via the portal.
2. **Analysis**: The system triggers a call to the **Gemini AI API**, which analyzes the text, assigns priority, and suggests a category.
3. **Analytics Update**: The management dashboard updates its **priority graphs** and **heatmaps** in real-time.
4. **Resolution**: Management reviews the AI-analyzed data and marks it "In Progress" or "Resolved."
5. **Notification**: Upon resolution, the student receives an automated **Email Alert** confirming the closure of the ticket.

---

## 🌟 5. Future Enhancements
- **Multi-Campus Support**: Scaling the system to support multiple universities simultaneously.
- **Predictive Maintenance**: Using historical data to predict facility failures before they happen.
- **Voice-to-Ticket**: Allowing students to record voice notes that AI converts into structured tickets.

---
**CampusCare — Making Campus Life Smarter with AI.**
