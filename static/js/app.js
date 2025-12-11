// Global state
let currentUser = null;
let allLessons = [];
let allCategories = [];

// Initialize app
document.addEventListener('DOMContentLoaded', function() {
    loadCategories();
    
    // Check if user exists in localStorage
    const savedUser = localStorage.getItem('currentUser');
    if (savedUser) {
        currentUser = JSON.parse(savedUser);
        showMainContent();
    }
});

// Create new user
async function createUser() {
    const name = document.getElementById('userName').value.trim();
    const age = document.getElementById('userAge').value;
    
    if (!name) {
        alert('Please enter your name! 😊');
        return;
    }
    
    try {
        const response = await fetch('/api/users/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ name, age: age ? parseInt(age) : null })
        });
        
        if (response.ok) {
            const user = await response.json();
            currentUser = user;
            localStorage.setItem('currentUser', JSON.stringify(user));
            showMainContent();
        }
    } catch (error) {
        console.error('Error creating user:', error);
        alert('Oops! Something went wrong. Please try again.');
    }
}

// Show main content
function showMainContent() {
    document.getElementById('userSetup').style.display = 'none';
    document.getElementById('userWelcome').style.display = 'block';
    document.getElementById('welcomeMessage').textContent = 
        `Welcome, ${currentUser.name}! 🎉 Let's start learning!`;
    document.getElementById('mainContent').style.display = 'block';
    
    loadLessons();
    loadProgress();
}

// Load categories
async function loadCategories() {
    try {
        const response = await fetch('/api/lessons/categories/list');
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

// Load user progress
async function loadProgress() {
    if (!currentUser) return;
    
    try {
        const response = await fetch(`/api/users/${currentUser.id}/progress`);
        const data = await response.json();
        
        const progressContainer = document.getElementById('progressContainer');
        
        if (data.progress.length === 0) {
            progressContainer.innerHTML = '<p>Start your first lesson to see your progress! 🚀</p>';
            return;
        }
        
        const completedLessons = data.progress.filter(p => p.completed === 100).length;
        const totalProgress = Math.round(
            data.progress.reduce((sum, p) => sum + p.completed, 0) / data.progress.length
        );
        
        progressContainer.innerHTML = `
            <div style="text-align: center;">
                <h3>🌟 You're doing great!</h3>
                <p style="font-size: 1.5em; margin: 20px 0;">
                    ${completedLessons} lessons completed!
                </p>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: ${totalProgress}%">
                        ${totalProgress}%
                    </div>
                </div>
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
