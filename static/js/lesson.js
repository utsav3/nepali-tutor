// Get lesson ID from URL
const urlParts = window.location.pathname.split('/');
const lessonId = parseInt(urlParts[urlParts.length - 1]);

let currentLesson = null;
let currentUser = null;

// Load lesson on page load
document.addEventListener('DOMContentLoaded', async function() {
    await getCurrentUser();
    loadLesson();
});

async function getCurrentUser() {
    try {
        const response = await fetch('/api/users/me', {
            credentials: 'include'
        });
        const data = await response.json();
        currentUser = data.user;
    } catch (error) {
        console.error('Error getting user:', error);
    }
}

// Load lesson data
async function loadLesson() {
    try {
        const response = await fetch(`/api/lessons/${lessonId}`, {
            credentials: 'include'
        });
        currentLesson = await response.json();
        
        // Display lesson
        document.getElementById('lessonTitle').textContent = currentLesson.title;
        document.getElementById('lessonCategory').textContent = currentLesson.category.toUpperCase();
        document.getElementById('lessonLevel').textContent = `Level ${currentLesson.level}`;
        
        // Render markdown-style content as HTML
        const contentHtml = currentLesson.content
            .replace(/^# (.*$)/gim, '<h1>$1</h1>')
            .replace(/^## (.*$)/gim, '<h2>$1</h2>')
            .replace(/^### (.*$)/gim, '<h3>$1</h3>')
            .replace(/\*\*(.*)\*\*/gim, '<strong>$1</strong>')
            .replace(/\*(.*)\*/gim, '<em>$1</em>')
            .replace(/^- (.*$)/gim, '<li>$1</li>')
            .replace(/\n\n/g, '</p><p>')
            .replace(/(<li>.*<\/li>)/s, '<ul>$1</ul>');
        
        document.getElementById('lessonBody').innerHTML = `<p>${contentHtml}</p>`;
        
    } catch (error) {
        console.error('Error loading lesson:', error);
        document.getElementById('lessonBody').innerHTML = 
            '<p>Sorry, there was an error loading this lesson. Please try again later.</p>';
    }
}

// Speak the entire lesson
async function speakLesson() {
    if (!currentLesson) return;
    
    // Extract text content without markdown symbols
    const textContent = currentLesson.content
        .replace(/[#*]/g, '')
        .replace(/\n\n/g, ' ')
        .trim();
    
    // For now, we'll speak the title in Nepali
    const nepaliText = extractNepaliText(textContent);
    
    if (nepaliText) {
        await speakText(nepaliText, 'ne');
    } else {
        alert('Click on individual Nepali words to hear their pronunciation! 🔊');
    }
}

// Extract Nepali text from content
function extractNepaliText(text) {
    // Simple regex to find Devanagari script
    const nepaliRegex = /[\u0900-\u097F]+/g;
    const matches = text.match(nepaliRegex);
    return matches ? matches.join(' ') : '';
}

// Speak text utility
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

// Mark lesson as complete
async function markComplete() {
    if (!currentUser || !currentLesson) {
        alert('Please set up your profile first!');
        return;
    }
    
    try {
        const response = await fetch('/api/lessons/progress', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                user_id: currentUser.id,
                lesson_id: currentLesson.id,
                completed: 100,
                score: 100
            })
        });
        
        if (response.ok) {
            alert('🎉 Awesome job! Lesson completed!');
            // Move to next lesson
            nextLesson();
        }
    } catch (error) {
        console.error('Error marking lesson complete:', error);
    }
}

// Voice practice
function startVoicePractice() {
    // For now, use browser's speech recognition if available
    if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        const recognition = new SpeechRecognition();
        
        recognition.lang = 'ne-NP'; // Nepali
        recognition.continuous = false;
        recognition.interimResults = false;
        
        recognition.onstart = function() {
            document.getElementById('practiceArea').innerHTML = 
                '<p>🎤 Listening... Speak in Nepali!</p>';
        };
        
        recognition.onresult = function(event) {
            const transcript = event.results[0][0].transcript;
            document.getElementById('practiceArea').innerHTML = 
                `<p>You said: <strong>${transcript}</strong></p>
                 <p>Great effort! Keep practicing! 🌟</p>
                 <button onclick="startVoicePractice()" class="btn btn-secondary">🎤 Try Again</button>`;
        };
        
        recognition.onerror = function(event) {
            document.getElementById('practiceArea').innerHTML = 
                `<p>Couldn't hear you. Make sure your microphone is working!</p>
                 <button onclick="startVoicePractice()" class="btn btn-secondary">🎤 Try Again</button>`;
        };
        
        recognition.start();
    } else {
        alert('Speech recognition is not supported in your browser. Try using Chrome! 🌐');
    }
}

// Navigate to previous lesson
function previousLesson() {
    if (lessonId > 1) {
        window.location.href = `/lesson/${lessonId - 1}`;
    } else {
        alert('This is the first lesson!');
    }
}

// Navigate to next lesson
function nextLesson() {
    window.location.href = `/lesson/${lessonId + 1}`;
}
