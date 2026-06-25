function loadStats() {
  fetch('/api/stats')
    .then(r => r.json())
    .then(data => {
      document.getElementById('total-today').textContent    = data.total_today;
      document.getElementById('total-critical').textContent = data.critical;
      document.getElementById('total-warning').textContent  = data.warning;
    });
}

function loadThreats() {
  fetch('/api/threats')
    .then(r => r.json())
    .then(threats => {
      const tbody = document.getElementById('threat-table-body');
      if (threats.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" style="text-align:center;color:#888;">No threats detected yet. Run a simulation above!</td></tr>';
        return;
      }
      tbody.innerHTML = threats.map((t, i) => `
        <tr>
          <td>${i + 1}</td>
          <td style="color:#4fc3f7;font-family:monospace;">${t.ip_address}</td>
          <td>${t.attack_type}</td>
          <td><span class="badge ${t.severity}">${t.severity}</span></td>
          <td>${t.port || '-'}</td>
          <td>${t.country}</td>
          <td>${t.timestamp}</td>
        </tr>
      `).join('');
    });
}

function simulate(type) {
  const status = document.getElementById('sim-status');
  status.textContent = '⏳ Simulating ' + type + ' attack...';
  fetch('/api/simulate/' + type, { method: 'POST' })
    .then(r => r.json())
    .then(() => {
      status.textContent = '✅ ' + type + ' simulation complete! Check the threat log below.';
      setTimeout(() => { loadThreats(); loadStats(); }, 1000);
    });
}

// Auto-refresh every 5 seconds
setInterval(() => { loadThreats(); loadStats(); }, 5000);

// Load on page open
loadThreats();
loadStats();