let currentUser = null;
let progressChart = null;
let categoryChart = null;

// Load progress on page load
document.addEventListener('DOMContentLoaded', async function() {
    // Get current user
    currentUser = await getCurrentUser();
    
    if (!currentUser) {
        window.location.href = '/';
        return;
    }
    
    loadProgressData();
});

async function getCurrentUser() {
    try {
        const response = await fetch('/api/users/me', {
            credentials: 'include'
        });
        const data = await response.json();
        return data.user;
    } catch (error) {
        console.error('Error getting current user:', error);
        return null;
    }
}

async function loadProgressData() {
    try {
        const response = await fetch(`/api/users/${currentUser.id}/progress`, {
            credentials: 'include'
        });
        const data = await response.json();
        
        displayStatistics(data.statistics);
        displayCharts(data);
        displayCategoryBreakdown(data.statistics.category_stats);
        displayRecentLessons(data.progress);
    } catch (error) {
        console.error('Error loading progress:', error);
    }
}

function displayStatistics(stats) {
    document.getElementById('totalLessons').textContent = stats.total_lessons;
    document.getElementById('completedLessons').textContent = stats.completed_lessons;
    document.getElementById('completionRate').textContent = stats.completion_percentage + '%';
    document.getElementById('avgScore').textContent = stats.average_score;
}

function displayCharts(data) {
    const stats = data.statistics;
    
    // Overall Progress Pie Chart
    const progressCtx = document.getElementById('progressChart').getContext('2d');
    
    if (progressChart) {
        progressChart.destroy();
    }
    
    progressChart = new Chart(progressCtx, {
        type: 'doughnut',
        data: {
            labels: ['Completed', 'In Progress'],
            datasets: [{
                data: [
                    stats.completed_lessons,
                    stats.total_lessons - stats.completed_lessons
                ],
                backgroundColor: ['#00b894', '#fdcb6e'],
                borderWidth: 0
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        font: { size: 14 },
                        padding: 15
                    }
                }
            }
        }
    });
    
    // Category Progress Bar Chart
    const categoryCtx = document.getElementById('categoryChart').getContext('2d');
    
    if (categoryChart) {
        categoryChart.destroy();
    }
    
    const categories = Object.keys(stats.category_stats);
    const completionRates = categories.map(cat => stats.category_stats[cat].completion_rate || 0);
    
    categoryChart = new Chart(categoryCtx, {
        type: 'bar',
        data: {
            labels: categories.map(cat => capitalizeFirst(cat)),
            datasets: [{
                label: 'Completion %',
                data: completionRates,
                backgroundColor: '#667eea',
                borderRadius: 8
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            scales: {
                y: {
                    beginAtZero: true,
                    max: 100,
                    ticks: {
                        callback: function(value) {
                            return value + '%';
                        }
                    }
                }
            },
            plugins: {
                legend: {
                    display: false
                }
            }
        }
    });
}

function displayCategoryBreakdown(categoryStats) {
    const container = document.getElementById('categoryDetails');
    
    const categoryIcons = {
        'alphabet': '🔤',
        'numbers': '🔢',
        'stories': '📖',
        'words': '📝',
        'phrases': '💬',
        'colors': '🎨',
        'family': '👨‍👩‍👧‍👦',
        'animals': '🐘',
        'food': '🍛'
    };
    
    const html = Object.keys(categoryStats).map(category => {
        const stats = categoryStats[category];
        const icon = categoryIcons[category] || '📚';
        const completionRate = stats.completion_rate || 0;
        
        return `
            <div class="category-stat-card">
                <div class="category-header">
                    <span class="category-icon">${icon}</span>
                    <h3>${capitalizeFirst(category)}</h3>
                </div>
                <div class="category-progress">
                    <div class="progress-bar-container">
                        <div class="progress-bar-fill" style="width: ${completionRate}%"></div>
                    </div>
                    <span class="progress-text">${stats.completed} / ${stats.total} lessons</span>
                </div>
                <div class="category-score">
                    Average Score: <strong>${Math.round(stats.avg_score)}</strong>
                </div>
            </div>
        `;
    }).join('');
    
    container.innerHTML = html;
}

function displayRecentLessons(progress) {
    const container = document.getElementById('recentLessons');
    
    // Sort by most recent (highest score or completion)
    const sorted = [...progress].sort((a, b) => b.completed - a.completed).slice(0, 10);
    
    if (sorted.length === 0) {
        container.innerHTML = '<p>No lessons started yet. Start learning! 🚀</p>';
        return;
    }
    
    const html = sorted.map(item => {
        const statusIcon = item.completed === 100 ? '✅' : '⏳';
        const statusText = item.completed === 100 ? 'Completed' : `${item.completed}% Complete`;
        
        return `
            <div class="lesson-progress-card">
                <div class="lesson-info">
                    <span class="status-icon">${statusIcon}</span>
                    <div>
                        <h4>${item.lesson_title}</h4>
                        <span class="category-badge">${item.category}</span>
                    </div>
                </div>
                <div class="lesson-stats">
                    <div class="status">${statusText}</div>
                    <div class="score">Score: ${Math.round(item.score)}</div>
                </div>
            </div>
        `;
    }).join('');
    
    container.innerHTML = html;
}

function capitalizeFirst(str) {
    return str.charAt(0).toUpperCase() + str.slice(1);
}
