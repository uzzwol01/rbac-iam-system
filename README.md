# 🔐 RBAC Identity & Access Management System

A web-based **Role-Based Access Control (RBAC)** system built in Python and Flask, demonstrating core **Identity and Access Management (IAM)** concepts including user provisioning, role assignment, permission enforcement, and audit logging.

---

## 🎯 What This Project Demonstrates

| IAM Concept | Implementation |
|---|---|
| **User Provisioning** | Create users with roles and department assignments |
| **User Deprovisioning** | Deactivate accounts and block all access instantly |
| **Role Assignment** | Four-tier role hierarchy with granular permissions |
| **Access Control Enforcement** | Permission matrix checked at every resource request |
| **Least Privilege Principle** | Each role only gets the permissions it needs |
| **Audit Logging** | Every action (grant, deny, change) is logged with timestamp |
| **Access Review** | Full user directory with status and role visibility |

---

## 🏗️ Architecture

```
rbac-system/
├── app.py          # Flask API + dashboard UI
├── database.py     # SQLite setup, seeding, and connection helper
├── rbac.db         # Auto-generated SQLite database (gitignored)
└── README.md
```

---

## 🔑 Role Permission Matrix

| Permission | Viewer | Analyst | Manager | Admin |
|---|:---:|:---:|:---:|:---:|
| View Reports | ✅ | ✅ | ✅ | ✅ |
| Edit Data | ❌ | ✅ | ✅ | ✅ |
| Export Data | ❌ | ✅ | ✅ | ✅ |
| View Audit Logs | ❌ | ❌ | ✅ | ✅ |
| Manage Users | ❌ | ❌ | ✅ | ✅ |
| Admin Panel | ❌ | ❌ | ❌ | ✅ |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/rbac-system.git
cd rbac-system

# Install dependencies
pip install flask

# Run the application
python app.py
```

Open your browser and go to: **http://localhost:5000**

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/users` | List all users |
| `POST` | `/api/users` | Provision a new user |
| `DELETE` | `/api/users/<username>` | Deprovision a user |
| `PATCH` | `/api/users/<username>/role` | Reassign a user's role |
| `GET` | `/api/access?username=&resource=` | Check access permission |
| `GET` | `/api/logs` | Retrieve audit log (last 50 entries) |

### Example: Provision a User
```bash
curl -X POST http://localhost:5000/api/users \
  -H "Content-Type: application/json" \
  -d '{"username":"john.doe","email":"john@company.com","department":"IT","role":"analyst"}'
```

### Example: Check Access
```bash
curl "http://localhost:5000/api/access?username=john.doe&resource=edit_data"
```

---

## 🛡️ Key Security Concepts Applied

- **Principle of Least Privilege** — users receive only the permissions required for their role
- **Separation of Duties** — admin functions are isolated to the admin role only
- **Non-repudiation** — every access attempt (granted or denied) is recorded in the audit log with timestamp
- **Access Revocation** — deprovisioned users are instantly denied all access
- **Centralized Access Control** — all permission decisions flow through a single permission matrix

---

## 📸 Features

- **Live Dashboard** — provision, deprovision, and manage users through a clean web UI
- **Real-time Access Checks** — instantly see whether a user can access a given resource
- **Audit Trail** — full log of every IAM action taken
- **Demo Users** — four pre-seeded users (admin, manager, analyst, viewer) for quick testing
- **REST API** — all functionality exposed via JSON API endpoints

---

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **Database:** SQLite
- **Frontend:** HTML, CSS, Vanilla JavaScript
- **API:** RESTful JSON

---

## 🔭 Future Enhancements

- [ ] Password hashing and JWT authentication
- [ ] Multi-factor authentication (MFA) simulation
- [ ] Time-based access restrictions (e.g., no access after hours)
- [ ] Automated access certification / review workflows
- [ ] Integration with LDAP/Active Directory (simulated)
- [ ] Export audit logs to CSV/PDF

---

## 👤 Author

**Ujjwal Dhakal**
- LinkedIn: [linkedin.com/in/ujjwal-dhakal-67bb763a4](https://www.linkedin.com/in/ujjwal-dhakal-67bb763a4)
- Email: dhakalujjwal16@gmail.com

---

## 📄 License

MIT License — free to use and modify.
