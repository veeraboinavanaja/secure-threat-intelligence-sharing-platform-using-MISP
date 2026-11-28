# 🛡️ Secure Threat Intelligence Sharing Platform Implementation using MISP

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue.svg?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-2.1.7-green.svg?style=flat&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![MySQL](https://img.shields.io/badge/Database-MySQL-orange.svg?style=flat&logo=mysql&logoColor=white)](https://www.mysql.com/)
[![Threat Intelligence](https://img.shields.io/badge/Threat%20Intel-Maltiverse%20%7C%20MISP-red.svg)](https://maltiverse.com/)

A centralized enterprise security solution designed to monitor employee web browsing, automate malicious URL/domain detection using real-time threat intelligence feeds, prevent insider threats, and share Indicators of Compromise (IOCs) across organizational networks.

---

## 📌 Project Overview

Modern cyber threats often exploit employee web access to infiltrate enterprise infrastructure. This platform integrates threat intelligence platforms with automated domain reputation verification to prevent malicious network activity before damage occurs.

### Key Capabilities:
- 🔍 **Real-Time Domain & IP Reputation Checking**: Automatically resolves requested domains to IP addresses and queries threat intelligence intelligence feeds (Maltiverse API / MISP) to classify domains as safe or malicious.
- 🛑 **Proactive Threat Blocking**: Dynamically permits navigation to verified clean domains while instantly blocking and logging access to suspicious or malicious web resources.
- 📊 **Threat Activity Analytics & Visualization**: Generates analytical graphs using `matplotlib` to provide administrators with clear visibility into employee activities and threat exposure.
- 👥 **Role-Based Access Control (RBAC)**:
  - **Admin**: Monitor all employee browsing logs, add and manage employee credentials, and analyze threat distribution charts.
  - **Employee**: Secure portal to request and verify external web domains and review shared organization-wide threat indicators.
- 🗄️ **Audit Logging**: Comprehensive database logging of all domain requests, classifications, timestamps, and suspicious access attempts.

---

## 🏗️ System Architecture & Workflow

```text
       [ Employee / User ]
                │
                ▼ (Requests Web Resource / URL)
       ┌──────────────────┐
       │   Django App     │
       └────────┬─────────┘
                │
                ├─► Resolves DNS (socket.gethostbyname)
                │
                ├─► Threat Intel Query (Maltiverse API / MISP)
                │
                ▼
      ┌────────────────────┐
      │  Classification    │
      └─────────┬──────────┘
                │
       ┌────────┴────────┐
       ▼                 ▼
[ Neutral / Safe ]   [ Malicious / Threat ]
   - Access Allowed     - Access Blocked
   - Logged to DB       - Threat Alert Logged
                         - Admin Visualization
```

---

## 📁 Repository Structure

```text
secure-threat-intelligence-sharing-platform-using-MISP/
│
├── manage.py                          # Django management script
├── requirements.txt                   # Project Python dependencies
├── .gitignore                         # Git exclusion rules
├── README.md                          # Project documentation
│
├── ThreatSharing/                     # Django Project Configuration
│   ├── __init__.py
│   ├── settings.py                    # Project configuration, apps & database settings
│   ├── urls.py                        # Root URL routing
│   └── wsgi.py                        # WSGI entrypoint for deployment
│
├── ThreatSharingApp/                  # Core Security Application
│   ├── __init__.py
│   ├── admin.py                       # Admin panel registrations
│   ├── apps.py                        # Application metadata
│   ├── models.py                      # Data models
│   ├── tests.py                       # Unit tests
│   ├── urls.py                        # App-level route configurations
│   └── views.py                       # Business logic, API calls & threat logging
│
├── templates/                         # User Interface Templates
│   ├── index.html                     # Main portal homepage
│   ├── AdminLogin.html                # Administrator login
│   ├── AdminScreen.html               # Admin dashboard & analytics
│   ├── UserLogin.html                 # Employee portal login
│   ├── UserScreen.html                # Employee dashboard
│   ├── AccessPages.html               # Real-time URL threat scanner
│   └── AddEmp.html                    # Employee registration
│
├── static/                            # CSS & UI Stylesheets
│   ├── default.css
│   └── style.css
│
├── database/                          # Database Scripts
│   └── threat.sql                     # MySQL database schema (threats & employees tables)
│
├── samples/                           # Standalone Testing Scripts
│   ├── malicious-url.txt              # Sample malicious domains for testing
│   ├── test_maltiverse.py             # Maltiverse API diagnostic script
│   └── test_dns.py                    # DNS resolution testing
│
└── docs/                              # Project Documentation
    └── SCREENS.docx                   # Application screenshots & UI references
```

---

## ⚙️ Installation & Setup

### 1. Prerequisites
- Python 3.7+
- MySQL Server (XAMPP / WAMP / Standalone MySQL)

### 2. Clone the Repository
```bash
git clone https://github.com/veeraboinavanaja/secure-threat-intelligence-sharing-platform-using-MISP.git
cd secure-threat-intelligence-sharing-platform-using-MISP
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Database Setup
1. Start your MySQL server.
2. Import the schema script located at `database/threat.sql`:
```bash
mysql -u root -p < database/threat.sql
```
*(Default configuration connects to MySQL on `127.0.0.1:3306`, user: `root`, password: `root`, database: `threat`). Update credentials in `ThreatSharingApp/views.py` if your database credentials differ.*

### 5. Run the Server
```bash
python manage.py runserver
```
Visit `http://127.0.0.1:8000/` in your browser.

---

## 🔐 Credentials & Default Accounts

- **Admin Login**:
  - **Username**: `admin`
  - **Password**: `admin`
- **Employee Login**:
  - Register new employees through the Admin Dashboard (`Add Employee Details`).

---

## 🛠️ Tech Stack

- **Backend Framework**: Django (Python)
- **Database**: MySQL, PyMySQL
- **Threat Intelligence**: Maltiverse API, MISP (Malware Information Sharing Platform)
- **Data Visualization**: Matplotlib, NumPy
- **Frontend**: HTML5, CSS3, Django Template Language

---

## 👩‍💻 Author

**Vanaja Veeraboina**  
*Python and SQL Data Developer*  
- [GitHub Profile](https://github.com/veeraboinavanaja)
- [LinkedIn Profile](https://linkedin.com/in/veeraboinavanaja)
