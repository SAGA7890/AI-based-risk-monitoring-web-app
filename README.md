🛡️ AI-Based Risk Monitoring Web Application
📌 Project Overview

This project is an AI-based secure web application that monitors real-time user behavior in an e-commerce environment and detects suspicious or abnormal activities using a risk-scoring mechanism.
Instead of relying only on traditional authentication, the system continuously evaluates user actions to improve security and fraud prevention.

🎯 Objectives

Detect abnormal user behavior based on actions

Assign risk levels (LOW / MEDIUM / HIGH)

Secure APIs using JWT authentication

Maintain activity logs for security monitoring

Provide an admin dashboard for log analysis

🔑 Key Features

JWT-based secure login

Real-time user action tracking

Risk scoring engine

Threat status visualization

Admin logs dashboard

Frontend–backend separation

Ethical and privacy-aware design

🧠 How It Works (Simple Flow)

User logs in using credentials

Backend generates a JWT token

User performs actions (page load, add to cart, checkout)

Actions are sent to backend

Backend calculates risk score

Risk level is returned and displayed

Logs are stored and visible to admin

🛒 Demo Scenario (E-Commerce)

Multiple products available

Cart actions tracked

Rapid or abnormal actions increase risk

Threat level updates in real time

🧩 Technology Stack
Frontend

HTML

CSS

JavaScript

Backend

Python (Flask)

JWT (PyJWT)

Flask-CORS

Database

SQLite

Deployment

Frontend: GitHub Pages

Backend: Render

📂 Project Structure
AI-based-risk-monitoring-web-app/
├── frontend/
│   ├── login.html
│   ├── shop.html
│   ├── admin.html
│   ├── login.css
│   ├── shop.css
│   ├── admin.css
│   ├── shop.js
│   ├── admin.js
│
├── backend/
│   ├── app.py
│   ├── users.db
│   ├── requirements.txt
│   ├── Procfile
│
├── README.md

🚀 How to Run Locally
Backend
cd backend
pip install -r requirements.txt
python app.py


Backend runs at:

http://127.0.0.1:5000

Frontend

Open login.html directly in browser or via GitHub Pages.

🔐 Admin Logs

Logs include user, action, IP, timestamp, and risk score

Accessible via admin.html

Designed for security monitoring only

⚠️ Ethical Considerations

No real user data used

No real payment processing

No real brand impersonation

Designed only for educational and security demonstration purposes

🧪 Risk Definition

A threat is defined as abnormal or suspicious user behavior that deviates from normal usage patterns and may pose a potential risk to the system.

🧠 Interview One-Liner

“This project demonstrates how modern web applications detect suspicious user behavior using JWT authentication and risk-based activity monitoring.”

👨‍💻 Author

Saravana Ganesh
Final Year CSE Student
GitHub: https://github.com/SAGA7890
