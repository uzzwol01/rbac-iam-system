"""
Role-Based Access Control (RBAC) System
----------------------------------------
Author: Ujjwal Dhakal
Description: A web-based RBAC system that demonstrates core Identity and
             Access Management (IAM) concepts including user provisioning,
             role assignment, permission enforcement, and access reviews.
"""

from flask import Flask, request, jsonify, render_template_string
from database import db_init, get_db
import datetime

app = Flask(__name__)
app.config['DATABASE'] = 'rbac.db'

# ── Initialize database on startup ──────────────────────────────────────────
with app.app_context():
    db_init(app)


# ════════════════════════════════════════════════════════════════════════════
#  HTML DASHBOARD (single-page UI)
# ════════════════════════════════════════════════════════════════════════════

DASHBOARD_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <title>RBAC System — IAM Dashboard</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { font-family: Arial, sans-serif; background: #f0f4f8; color: #1a1a2e; }
    header { background: #1F4E79; color: white; padding: 18px 32px; }
    header h1 { font-size: 1.5rem; }
    header p  { font-size: 0.85rem; opacity: 0.8; margin-top: 4px; }
    .container { max-width: 1100px; margin: 30px auto; padding: 0 20px; }
    .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; }
    .card { background: white; border-radius: 8px; padding: 22px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.08); }
    .card h2 { color: #1F4E79; font-size: 1rem; margin-bottom: 14px;
               border-bottom: 2px solid #e2e8f0; padding-bottom: 8px; }
    input, select { width: 100%; padding: 8px 10px; margin: 6px 0 12px;
                    border: 1px solid #cbd5e0; border-radius: 5px; font-size: 0.9rem; }
    button { background: #1F4E79; color: white; border: none; padding: 9px 18px;
             border-radius: 5px; cursor: pointer; font-size: 0.9rem; width: 100%; }
    button:hover { background: #2d6a9f; }
    .btn-red  { background: #c0392b; }
    .btn-red:hover { background: #e74c3c; }
    .btn-green { background: #1a7a4a; }
    .btn-green:hover { background: #27ae60; }
    .msg { margin-top: 10px; padding: 10px; border-radius: 5px; font-size: 0.85rem;
           display: none; }
    .msg.ok  { background: #d4edda; color: #155724; display: block; }
    .msg.err { background: #f8d7da; color: #721c24; display: block; }
    table { width: 100%; border-collapse: collapse; font-size: 0.85rem; margin-top: 8px; }
    th { background: #1F4E79; color: white; padding: 8px 10px; text-align: left; }
    td { padding: 7px 10px; border-bottom: 1px solid #e2e8f0; }
    tr:nth-child(even) { background: #f7fafc; }
    .badge { display: inline-block; padding: 2px 8px; border-radius: 12px;
             font-size: 0.75rem; font-weight: bold; }
    .badge-admin   { background: #fde8d8; color: #c0392b; }
    .badge-analyst { background: #d8eafd; color: #1F4E79; }
    .badge-viewer  { background: #d8fde8; color: #1a7a4a; }
    .badge-manager { background: #fdf8d8; color: #7a5c1a; }
    .full { grid-column: 1 / -1; }
    label { font-size: 0.85rem; color: #555; font-weight: bold; }
  </style>
</head>
<body>
<header>
  <h1>🔐 RBAC Identity & Access Management System</h1>
  <p>User Provisioning · Role Assignment · Permission Enforcement · Access Review</p>
</header>

<div class="container">
  <div class="grid">

    <!-- PROVISION USER -->
    <div class="card">
      <h2>➕ Provision New User</h2>
      <label>Username</label>
      <input id="prov-user" placeholder="e.g. john.smith"/>
      <label>Email</label>
      <input id="prov-email" type="email" placeholder="john@company.com"/>
      <label>Department</label>
      <input id="prov-dept" placeholder="e.g. IT Security"/>
      <label>Assign Role</label>
      <select id="prov-role">
        <option value="viewer">Viewer</option>
        <option value="analyst">Analyst</option>
        <option value="manager">Manager</option>
        <option value="admin">Admin</option>
      </select>
      <button class="btn-green" onclick="provisionUser()">Provision User</button>
      <div id="prov-msg" class="msg"></div>
    </div>

    <!-- CHECK ACCESS -->
    <div class="card">
      <h2>🔎 Check Access Permission</h2>
      <label>Username</label>
      <input id="chk-user" placeholder="Enter username"/>
      <label>Resource to Access</label>
      <select id="chk-resource">
        <option value="view_reports">View Reports</option>
        <option value="edit_data">Edit Data</option>
        <option value="manage_users">Manage Users</option>
        <option value="admin_panel">Admin Panel</option>
        <option value="export_data">Export Data</option>
        <option value="view_logs">View Audit Logs</option>
      </select>
      <button onclick="checkAccess()">Check Access</button>
      <div id="chk-msg" class="msg"></div>
    </div>

    <!-- DEPROVISION USER -->
    <div class="card">
      <h2>🚫 Deprovision User</h2>
      <label>Username to Deactivate</label>
      <input id="dep-user" placeholder="Enter username"/>
      <button class="btn-red" onclick="deprovisionUser()">Deprovision User</button>
      <div id="dep-msg" class="msg"></div>
    </div>

    <!-- REASSIGN ROLE -->
    <div class="card">
      <h2>🔄 Reassign Role</h2>
      <label>Username</label>
      <input id="re-user" placeholder="Enter username"/>
      <label>New Role</label>
      <select id="re-role">
        <option value="viewer">Viewer</option>
        <option value="analyst">Analyst</option>
        <option value="manager">Manager</option>
        <option value="admin">Admin</option>
      </select>
      <button onclick="reassignRole()">Update Role</button>
      <div id="re-msg" class="msg"></div>
    </div>

    <!-- USER DIRECTORY -->
    <div class="card full">
      <h2>👥 User Directory & Access Review</h2>
      <button onclick="loadUsers()" style="width:auto;margin-bottom:12px;">🔄 Refresh</button>
      <table id="user-table">
        <thead><tr><th>Username</th><th>Email</th><th>Department</th>
        <th>Role</th><th>Status</th><th>Created</th></tr></thead>
        <tbody id="user-tbody"><tr><td colspan="6" style="text-align:center;color:#888;">
        Click Refresh to load users</td></tr></tbody>
      </table>
    </div>

    <!-- AUDIT LOG -->
    <div class="card full">
      <h2>📋 Audit Log</h2>
      <button onclick="loadLogs()" style="width:auto;margin-bottom:12px;">🔄 Refresh Logs</button>
      <table>
        <thead><tr><th>Timestamp</th><th>Action</th><th>User</th><th>Details</th></tr></thead>
        <tbody id="log-tbody"><tr><td colspan="4" style="text-align:center;color:#888;">
        Click Refresh Logs to load</td></tr></tbody>
      </table>
    </div>

  </div>
</div>

<script>
  const api = (url, method='GET', body=null) =>
    fetch(url, {
      method,
      headers: {'Content-Type':'application/json'},
      body: body ? JSON.stringify(body) : null
    }).then(r => r.json());

  function showMsg(id, text, ok) {
    const el = document.getElementById(id);
    el.textContent = text;
    el.className = 'msg ' + (ok ? 'ok' : 'err');
  }

  async function provisionUser() {
    const username   = document.getElementById('prov-user').value.trim();
    const email      = document.getElementById('prov-email').value.trim();
    const department = document.getElementById('prov-dept').value.trim();
    const role       = document.getElementById('prov-role').value;
    if (!username || !email) return showMsg('prov-msg','Username and email are required.',false);
    const res = await api('/api/users','POST',{username,email,department,role});
    showMsg('prov-msg', res.message, res.success);
  }

  async function checkAccess() {
    const username = document.getElementById('chk-user').value.trim();
    const resource = document.getElementById('chk-resource').value;
    if (!username) return showMsg('chk-msg','Enter a username.',false);
    const res = await api(`/api/access?username=${username}&resource=${resource}`);
    showMsg('chk-msg',
      res.success
        ? `✅ ACCESS GRANTED — ${username} (${res.role}) can access "${resource}"`
        : `❌ ACCESS DENIED — ${res.message}`,
      res.success);
  }

  async function deprovisionUser() {
    const username = document.getElementById('dep-user').value.trim();
    if (!username) return showMsg('dep-msg','Enter a username.',false);
    const res = await api(`/api/users/${username}`,'DELETE');
    showMsg('dep-msg', res.message, res.success);
  }

  async function reassignRole() {
    const username = document.getElementById('re-user').value.trim();
    const role     = document.getElementById('re-role').value;
    if (!username) return showMsg('re-msg','Enter a username.',false);
    const res = await api(`/api/users/${username}/role`,'PATCH',{role});
    showMsg('re-msg', res.message, res.success);
  }

  async function loadUsers() {
    const res = await api('/api/users');
    const tbody = document.getElementById('user-tbody');
    if (!res.users || res.users.length === 0) {
      tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;color:#888;">No users found</td></tr>';
      return;
    }
    const badgeClass = r => ({'admin':'badge-admin','analyst':'badge-analyst',
      'viewer':'badge-viewer','manager':'badge-manager'}[r] || '');
    tbody.innerHTML = res.users.map(u => `
      <tr>
        <td><strong>${u.username}</strong></td>
        <td>${u.email}</td>
        <td>${u.department || '—'}</td>
        <td><span class="badge ${badgeClass(u.role)}">${u.role.toUpperCase()}</span></td>
        <td>${u.active ? '🟢 Active' : '🔴 Deprovisioned'}</td>
        <td>${u.created_at}</td>
      </tr>`).join('');
  }

  async function loadLogs() {
    const res = await api('/api/logs');
    const tbody = document.getElementById('log-tbody');
    if (!res.logs || res.logs.length === 0) {
      tbody.innerHTML = '<tr><td colspan="4" style="text-align:center;color:#888;">No logs yet</td></tr>';
      return;
    }
    tbody.innerHTML = res.logs.map(l => `
      <tr>
        <td>${l.timestamp}</td>
        <td><strong>${l.action}</strong></td>
        <td>${l.username}</td>
        <td>${l.details}</td>
      </tr>`).join('');
  }

  // Auto-load on page open
  loadUsers();
  loadLogs();
</script>
</body>
</html>
"""


# ════════════════════════════════════════════════════════════════════════════
#  ROUTES
# ════════════════════════════════════════════════════════════════════════════

@app.route('/')
def dashboard():
    return render_template_string(DASHBOARD_HTML)


# ── GET all users / POST provision new user ──────────────────────────────────
@app.route('/api/users', methods=['GET', 'POST'])
def users():
    db = get_db(app)

    if request.method == 'GET':
        rows = db.execute(
            "SELECT username, email, department, role, active, created_at FROM users ORDER BY created_at DESC"
        ).fetchall()
        return jsonify({'users': [dict(r) for r in rows]})

    # POST — provision
    data = request.get_json()
    username   = data.get('username', '').strip().lower()
    email      = data.get('email', '').strip()
    department = data.get('department', '').strip()
    role       = data.get('role', 'viewer')

    if not username or not email:
        return jsonify({'success': False, 'message': 'Username and email are required.'})

    if role not in ('viewer', 'analyst', 'manager', 'admin'):
        return jsonify({'success': False, 'message': 'Invalid role.'})

    existing = db.execute("SELECT id FROM users WHERE username=?", (username,)).fetchone()
    if existing:
        return jsonify({'success': False, 'message': f'User "{username}" already exists.'})

    db.execute(
        "INSERT INTO users (username, email, department, role, active, created_at) VALUES (?,?,?,?,1,?)",
        (username, email, department, role, datetime.datetime.now().strftime('%Y-%m-%d %H:%M'))
    )
    _log(db, 'PROVISION', username, f'Role: {role} | Dept: {department}')
    db.commit()
    return jsonify({'success': True, 'message': f'User "{username}" provisioned with role "{role}".'})


# ── DELETE — deprovision user ────────────────────────────────────────────────
@app.route('/api/users/<username>', methods=['DELETE'])
def deprovision(username):
    db = get_db(app)
    user = db.execute("SELECT id, active FROM users WHERE username=?", (username,)).fetchone()
    if not user:
        return jsonify({'success': False, 'message': f'User "{username}" not found.'})
    if not user['active']:
        return jsonify({'success': False, 'message': f'User "{username}" is already deprovisioned.'})
    db.execute("UPDATE users SET active=0 WHERE username=?", (username,))
    _log(db, 'DEPROVISION', username, 'Account deactivated')
    db.commit()
    return jsonify({'success': True, 'message': f'User "{username}" has been deprovisioned.'})


# ── PATCH — reassign role ────────────────────────────────────────────────────
@app.route('/api/users/<username>/role', methods=['PATCH'])
def update_role(username):
    db  = get_db(app)
    data = request.get_json()
    new_role = data.get('role', '')
    if new_role not in ('viewer', 'analyst', 'manager', 'admin'):
        return jsonify({'success': False, 'message': 'Invalid role.'})
    user = db.execute("SELECT role, active FROM users WHERE username=?", (username,)).fetchone()
    if not user:
        return jsonify({'success': False, 'message': f'User "{username}" not found.'})
    if not user['active']:
        return jsonify({'success': False, 'message': 'Cannot reassign role for a deprovisioned user.'})
    old_role = user['role']
    db.execute("UPDATE users SET role=? WHERE username=?", (new_role, username))
    _log(db, 'ROLE_CHANGE', username, f'{old_role} → {new_role}')
    db.commit()
    return jsonify({'success': True, 'message': f'Role updated: {old_role} → {new_role} for "{username}".'})


# ── GET — check access ───────────────────────────────────────────────────────
@app.route('/api/access', methods=['GET'])
def check_access():
    username = request.args.get('username', '').strip().lower()
    resource = request.args.get('resource', '').strip()
    db = get_db(app)

    user = db.execute(
        "SELECT role, active FROM users WHERE username=?", (username,)
    ).fetchone()

    if not user:
        _log(db, 'ACCESS_DENIED', username, f'Unknown user → {resource}')
        db.commit()
        return jsonify({'success': False, 'message': f'User "{username}" not found.'})

    if not user['active']:
        _log(db, 'ACCESS_DENIED', username, f'Deprovisioned user → {resource}')
        db.commit()
        return jsonify({'success': False, 'message': f'User "{username}" is deprovisioned.'})

    # Permission matrix
    PERMISSIONS = {
        'viewer':   ['view_reports'],
        'analyst':  ['view_reports', 'edit_data', 'export_data'],
        'manager':  ['view_reports', 'edit_data', 'export_data', 'view_logs', 'manage_users'],
        'admin':    ['view_reports', 'edit_data', 'export_data', 'view_logs', 'manage_users', 'admin_panel'],
    }

    role = user['role']
    allowed = resource in PERMISSIONS.get(role, [])
    action = 'ACCESS_GRANTED' if allowed else 'ACCESS_DENIED'
    _log(db, action, username, f'{role} → {resource}')
    db.commit()

    if allowed:
        return jsonify({'success': True, 'role': role, 'message': f'Access granted to {resource}.'})
    return jsonify({'success': False, 'message': f'Role "{role}" does not have permission for "{resource}".'})


# ── GET audit logs ───────────────────────────────────────────────────────────
@app.route('/api/logs', methods=['GET'])
def get_logs():
    db = get_db(app)
    rows = db.execute(
        "SELECT timestamp, action, username, details FROM audit_log ORDER BY id DESC LIMIT 50"
    ).fetchall()
    return jsonify({'logs': [dict(r) for r in rows]})


# ── Helper: write audit log entry ────────────────────────────────────────────
def _log(db, action, username, details):
    db.execute(
        "INSERT INTO audit_log (timestamp, action, username, details) VALUES (?,?,?,?)",
        (datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), action, username, details)
    )


if __name__ == '__main__':
    app.run(debug=True, port=5000)
