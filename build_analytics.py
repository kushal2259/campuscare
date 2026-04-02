import os
import re

path = r'c:\campuscare\portal\template\analytics.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

replacement_body = '''        <div class="dashboard">
            <div class="page-header">
                <h2>Analytics Overview</h2>
                <button class="action-btn" onclick="alert('Export not implemented')"><i class="fas fa-download"></i> Export Data</button>
            </div>
            
            <div class="charts" style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 20px;">
                <div class="card">
                    <div class="card-header">
                        <h3 class="card-title">Complaints by Category</h3>
                        <div class="card-icon"><i class="fas fa-chart-pie"></i></div>
                    </div>
                    <div class="chart-container" style="position: relative; height: 300px;"><canvas id="categoryChart"></canvas></div>
                </div>

                <div class="card">
                    <div class="card-header">
                        <h3 class="card-title">Priority Breakdown</h3>
                        <div class="card-icon"><i class="fas fa-chart-bar"></i></div>
                    </div>
                    <div class="chart-container" style="position: relative; height: 300px;"><canvas id="priorityChart"></canvas></div>
                </div>
            </div>
        </div>
    </div>
    <script>
        document.addEventListener('DOMContentLoaded', function () {
            const categoryLabels = JSON.parse('{{ category_labels|escapejs }}' || '[]');
            const categoryData = JSON.parse('{{ category_data|escapejs }}' || '[]');
            const priorityLabels = JSON.parse('{{ priority_labels|escapejs }}' || '[]');
            const priorityData = JSON.parse('{{ priority_data|escapejs }}' || '[]');

            const categoryCtx = document.getElementById('categoryChart').getContext('2d');
            new Chart(categoryCtx, {
                type: 'doughnut',
                data: {
                    labels: categoryLabels,
                    datasets: [{
                        data: categoryData,
                        backgroundColor: ['#4361ee','#3f37c9','#4895ef','#4cc9f0','#f72585'],
                        borderWidth: 0
                    }]
                },
                options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { position: 'right' } }, cutout: '70%' }
            });

            const priorityCtx = document.getElementById('priorityChart').getContext('2d');
            new Chart(priorityCtx, {
                type: 'bar',
                data: {
                    labels: priorityLabels,
                    datasets: [{ label: 'Complaints', data: priorityData, backgroundColor: '#4361ee', borderRadius: 6 }]
                },
                options: { responsive: true, maintainAspectRatio: false, scales: { y: { beginAtZero: true, grid: { borderDash: [5, 5] } }, x: { grid: { display: false } } }, plugins: { legend: { display: false } } }
            });
        });
    </script>
</body>
</html>'''

new_content = re.sub(r'<div class="dashboard">.*', replacement_body, content, flags=re.DOTALL)

with open(path, 'w', encoding='utf-8') as f:
    f.write(new_content)
