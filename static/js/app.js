// Global state
let currentUser = null;
let allLessons = [];
let allCategories = [];

// Initialize app
document.addEventListener('DOMContentLoaded', async function() {
    loadCategories();
    await checkCurrentUser();
});

// Check if user is already logged in
async function checkCurrentUser() {
    try {
        const response = await fetch('/api/users/me', {
            credentials: 'include'
        });
        const data = await response.json();
        
        if (data.user) {
            currentUser = data.user;
            showMainContent();
        } else {
            // Show login form
            document.getElementById('userSetup').style.display = 'block';
            document.getElementById('userWelcome').style.display = 'none';
            document.getElementById('mainContent').style.display = 'none';
        }
    } catch (error) {
        console.error('Error checking user:', error);
        // Show login form on error
        document.getElementById('userSetup').style.display = 'block';
        document.getElementById('userWelcome').style.display = 'none';
        document.getElementById('mainContent').style.display = 'none';
    }
}

// Create new user or login
async function createUser() {
    const name = document.getElementById('userName').value.trim();
    const age = document.getElementById('userAge').value;
    
    if (!name) {
        alert('Please enter your name! 😊');
        return;
    }
    
    try {
        const response = await fetch('/api/users/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ name, age: age ? parseInt(age) : null }),
            credentials: 'include'
        });
        
        if (response.ok) {
            const user = await response.json();
            currentUser = user;
            showMainContent();
        }
    } catch (error) {
        console.error('Error creating user:', error);
        alert('Oops! Something went wrong. Please try again.');
    }
}

// Logout user
async function logoutUser() {
    try {
        await fetch('/api/users/logout', {
            method: 'POST',
            credentials: 'include'
        });
        
        currentUser = null;
        location.reload();
    } catch (error) {
        console.error('Error logging out:', error);
    }
}

// Show main content
function showMainContent() {
    document.getElementById('userSetup').style.display = 'none';
    document.getElementById('userWelcome').style.display = 'block';
    document.getElementById('welcomeMessage').innerHTML = `
        Welcome, ${currentUser.name}! 🎉 Let's start learning!
        <button onclick="logoutUser()" class="btn btn-outline" style="margin-left: 20px;">Logout</button>
    `;
    document.getElementById('mainContent').style.display = 'block';
    
    loadLessons();
    loadProgress();
    updateDailyChallenge();
}

// Load categories
async function loadCategories() {
    try {
        const response = await fetch('/api/lessons/categories/list', {
            credentials: 'include'
        });
        const data = await response.json();
        allCategories = data.categories;
        
        const categoriesList = document.getElementById('categoriesList');
        categoriesList.innerHTML = allCategories.map(cat => `
            <div class="category-card" onclick="filterByCategory('${cat.id}')">
                <span class="icon">${cat.icon}</span>
                <div>${cat.name}</div>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading categories:', error);
    }
}

// Filter lessons by category
function filterByCategory(categoryId) {
    const filteredLessons = allLessons.filter(lesson => lesson.category === categoryId);
    displayLessons(filteredLessons);
    
    // Highlight selected category
    document.querySelectorAll('.category-card').forEach(card => {
        card.classList.remove('active');
    });
    event.target.closest('.category-card').classList.add('active');
}

// Load lessons
async function loadLessons() {
    try {
        const response = await fetch('/api/lessons/');
        allLessons = await response.json();
        displayLessons(allLessons);
    } catch (error) {
        console.error('Error loading lessons:', error);
    }
}

// Display lessons
function displayLessons(lessons) {
    const lessonsList = document.getElementById('lessonsList');
    
    if (lessons.length === 0) {
        lessonsList.innerHTML = '<p>No lessons found. Try selecting a different category!</p>';
        return;
    }
    
    lessonsList.innerHTML = lessons.map(lesson => `
        <a href="/lesson/${lesson.id}" class="lesson-card">
            <div class="lesson-header">
                <span class="category-badge">${lesson.category}</span>
                <span class="level-badge">Level ${lesson.level}</span>
            </div>
            <h3>${lesson.title}</h3>
        </a>
    `).join('');
}

// Filter lessons by category
function filterLessons(category) {
    if (category === 'all') {
        displayLessons(allLessons);
    } else {
        const filtered = allLessons.filter(lesson => lesson.category === category);
        displayLessons(filtered);
    }
    
    // Update active button
    document.querySelectorAll('.filter-buttons .btn').forEach(btn => {
        btn.classList.remove('active');
    });
    event.target.classList.add('active');
}

// Update daily challenge progress
async function updateDailyChallenge() {
    if (!currentUser) return;
    
    try {
        const response = await fetch(`/api/users/${currentUser.id}/progress`, {
            credentials: 'include'
        });
        const data = await response.json();
        
        const stats = data.statistics || {};
        const completed = stats.completed_lessons || 0;
        const todayGoal = 3;
        const todayProgress = Math.min(completed % todayGoal, todayGoal);
        const progressPercent = (todayProgress / todayGoal) * 100;
        
        // Update progress bar
        const progressBar = document.querySelector('.featured-card .progress-fill');
        if (progressBar) {
            progressBar.style.width = progressPercent + '%';
        }
        
        // Update stats cards
        updateProgressStats(stats);
    } catch (error) {
        console.error('Error updating daily challenge:', error);
    }
}

// Update progress statistics cards
function updateProgressStats(stats) {
    const totalElement = document.getElementById('totalLessonsCompleted');
    const streakElement = document.getElementById('currentStreak');
    const scoreElement = document.getElementById('averageScore');
    const achievementText = document.getElementById('achievementText');
    
    if (totalElement) {
        totalElement.textContent = stats.completed_lessons || 0;
    }
    
    if (streakElement) {
        streakElement.textContent = Math.floor((stats.completed_lessons || 0) / 3);
    }
    
    if (scoreElement) {
        scoreElement.textContent = (stats.average_score || 0) + '%';
    }
    
    if (achievementText) {
        const completed = stats.completed_lessons || 0;
        if (completed === 0) {
            achievementText.textContent = 'Start learning to earn badges!';
        } else if (completed < 5) {
            achievementText.textContent = `${completed} lessons completed! Keep going!`;
        } else if (completed < 10) {
            achievementText.textContent = `${completed} lessons done! You're amazing!`;
        } else {
            achievementText.textContent = `${completed} lessons! You're a superstar! 🌟`;
        }
    }
}

// Load user progress
async function loadProgress() {
    if (!currentUser) return;
    
    try {
        const response = await fetch(`/api/users/${currentUser.id}/progress`, {
            credentials: 'include'
        });
        const data = await response.json();
        
        const progressContainer = document.getElementById('progressContainer');
        
        if (!data.progress || data.progress.length === 0) {
            progressContainer.innerHTML = '<p>Start your first lesson to see your progress! 🚀</p>';
            return;
        }
        
        const stats = data.statistics;
        
        progressContainer.innerHTML = `
            <div style="text-align: center;">
                <h3>🌟 You're doing great!</h3>
                <p style="font-size: 1.5em; margin: 20px 0;">
                    ${stats.completed_lessons} / ${stats.total_lessons} lessons completed!
                </p>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: ${stats.completion_percentage}%">
                        ${stats.completion_percentage}%
                    </div>
                </div>
                <p style="margin-top: 15px;">Average Score: <strong>${stats.average_score}</strong></p>
                <a href="/progress" class="btn btn-primary" style="margin-top: 20px; display: inline-block; text-decoration: none;">View Full Progress Dashboard 📊</a>
            </div>
        `;
    } catch (error) {
        console.error('Error loading progress:', error);
    }
}

// Utility function to speak text
async function speakText(text, lang = 'ne') {
    try {
        const response = await fetch('/api/voice/speak', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text, lang })
        });
        
        const data = await response.json();
        
        if (data.success) {
            const audio = new Audio(data.audio_url);
            audio.play();
        }
    } catch (error) {
        console.error('Error with text-to-speech:', error);
    }
}
