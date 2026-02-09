let currentGame = null;
let currentCategory = null;
let score = 0;
let currentQuestion = 0;

// Start game selection
function startGame(gameType) {
    currentGame = gameType;
    document.querySelector('.games-menu').style.display = 'none';
    document.getElementById('gameArea').style.display = 'block';
    loadCategories();
}

// Load available categories
async function loadCategories() {
    try {
        const response = await fetch('/api/games/categories', {
            credentials: 'include'
        });
        const data = await response.json();
        
        const grid = document.getElementById('categoriesGrid');
        grid.innerHTML = data.categories.map(cat => `
            <div class="category-card" onclick="selectCategory('${cat}')">
                <h3>${capitalizeFirst(cat)}</h3>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading categories:', error);
    }
}

// Select category and start game
function selectCategory(category) {
    currentCategory = category;
    document.getElementById('categorySelection').style.display = 'none';
    document.getElementById('gameContent').style.display = 'block';
    
    switch(currentGame) {
        case 'quiz':
            loadQuiz();
            break;
        case 'matching':
            loadMatchingGame();
            break;
        case 'scramble':
            loadWordScramble();
            break;
        case 'fillblank':
            loadFillInBlank();
            break;
    }
}

// Quiz Game
async function loadQuiz() {
    try {
        const response = await fetch(`/api/games/quiz/${currentCategory}?num_questions=5`);
        const data = await response.json();
        
        score = 0;
        currentQuestion = 0;
        displayQuizQuestion(data.questions);
    } catch (error) {
        console.error('Error loading quiz:', error);
    }
}

function displayQuizQuestion(questions) {
    if (currentQuestion >= questions.length) {
        showQuizResults(questions.length);
        return;
    }
    
    const question = questions[currentQuestion];
    const gameContent = document.getElementById('gameContent');
    
    gameContent.innerHTML = `
        <div class="quiz-container">
            <h2>Question ${currentQuestion + 1} of ${questions.length}</h2>
            <div class="score-display">Score: ${score}</div>
            <div class="question-box">
                <h3>${question.question}</h3>
                ${question.hint ? `<p class="hint">💡 Hint: ${question.hint}</p>` : ''}
            </div>
            <div class="options-grid">
                ${question.options.map(opt => `
                    <button class="option-btn" onclick="checkAnswer('${opt}', '${question.correct_answer}', ${JSON.stringify(questions).replace(/'/g, "&apos;")})">${opt}</button>
                `).join('')}
            </div>
        </div>
    `;
}

function checkAnswer(userAnswer, correctAnswer, questions) {
    if (userAnswer === correctAnswer) {
        score++;
        showFeedback("🎉 Correct! Great job!", true);
    } else {
        showFeedback(`❌ Oops! The correct answer is: ${correctAnswer}`, false);
    }
    
    setTimeout(() => {
        currentQuestion++;
        displayQuizQuestion(questions);
    }, 2000);
}

function showQuizResults(total) {
    const gameContent = document.getElementById('gameContent');
    const percentage = Math.round((score / total) * 100);
    
    let message = '';
    if (percentage === 100) message = '🏆 Perfect! You\'re a star!';
    else if (percentage >= 80) message = '🌟 Excellent work!';
    else if (percentage >= 60) message = '👍 Good job! Keep practicing!';
    else message = '💪 Keep trying! You\'ll get better!';
    
    gameContent.innerHTML = `
        <div class="results-container">
            <h2>Quiz Complete!</h2>
            <div class="score-big">${score} / ${total}</div>
            <div class="percentage">${percentage}%</div>
            <p class="result-message">${message}</p>
            <button onclick="loadQuiz()" class="btn btn-primary">Play Again</button>
            <button onclick="backToMenu()" class="btn btn-secondary">Back to Menu</button>
        </div>
    `;
}

// Matching Game
async function loadMatchingGame() {
    try {
        const response = await fetch(`/api/games/matching/${currentCategory}?num_pairs=6`);
        const data = await response.json();
        
        displayMatchingGame(data);
    } catch (error) {
        console.error('Error loading matching game:', error);
    }
}

function displayMatchingGame(data) {
    const gameContent = document.getElementById('gameContent');
    
    gameContent.innerHTML = `
        <div class="matching-container">
            <h2>Match the Words! 🎯</h2>
            <p>Click on pairs that match!</p>
            <div class="matching-grid">
                <div class="matching-column">
                    <h3>Nepali</h3>
                    ${data.nepali_words.map((word, i) => `
                        <button class="match-btn nepali" data-word="${word}" onclick="selectMatch(this, 'nepali')">${word}</button>
                    `).join('')}
                </div>
                <div class="matching-column">
                    <h3>English</h3>
                    ${data.english_words.map((word, i) => `
                        <button class="match-btn english" data-word="${word}" onclick="selectMatch(this, 'english')">${word}</button>
                    `).join('')}
                </div>
            </div>
            <div id="matchingFeedback"></div>
        </div>
    `;
    
    // Store pairs for checking
    window.matchingPairs = data.pairs;
    window.selectedNepali = null;
    window.selectedEnglish = null;
}

function selectMatch(button, type) {
    // Deselect previous selection of same type
    document.querySelectorAll(`.match-btn.${type}.selected`).forEach(btn => {
        btn.classList.remove('selected');
    });
    
    button.classList.add('selected');
    
    if (type === 'nepali') {
        window.selectedNepali = button.dataset.word;
    } else {
        window.selectedEnglish = button.dataset.word;
    }
    
    // Check if both are selected
    if (window.selectedNepali && window.selectedEnglish) {
        checkMatch();
    }
}

function checkMatch() {
    const isCorrect = window.matchingPairs.some(pair => 
        pair.nepali === window.selectedNepali && pair.english === window.selectedEnglish
    );
    
    const nepaliBtn = document.querySelector(`.match-btn.nepali[data-word="${window.selectedNepali}"]`);
    const englishBtn = document.querySelector(`.match-btn.english[data-word="${window.selectedEnglish}"]`);
    
    if (isCorrect) {
        nepaliBtn.classList.add('matched');
        englishBtn.classList.add('matched');
        nepaliBtn.disabled = true;
        englishBtn.disabled = true;
        showFeedback("✅ Perfect match!", true);
        
        // Check if all matched
        if (document.querySelectorAll('.match-btn.matched').length === window.matchingPairs.length * 2) {
            setTimeout(() => {
                showFeedback("🎉 You matched all words! Amazing!", true);
            }, 1000);
        }
    } else {
        nepaliBtn.classList.add('wrong');
        englishBtn.classList.add('wrong');
        showFeedback("❌ Try again!", false);
        
        setTimeout(() => {
            nepaliBtn.classList.remove('wrong', 'selected');
            englishBtn.classList.remove('wrong', 'selected');
        }, 1000);
    }
    
    window.selectedNepali = null;
    window.selectedEnglish = null;
}

// Word Scramble
async function loadWordScramble() {
    try {
        const response = await fetch(`/api/games/word-scramble/${currentCategory}`);
        const data = await response.json();
        
        displayWordScramble(data);
    } catch (error) {
        console.error('Error loading word scramble:', error);
    }
}

function displayWordScramble(data) {
    const gameContent = document.getElementById('gameContent');
    
    gameContent.innerHTML = `
        <div class="scramble-container">
            <h2>Unscramble the Word! 🔤</h2>
            <div class="scrambled-word">${data.scrambled}</div>
            <p class="hint">💡 Hint: ${data.hint}</p>
            <input type="text" id="scrambleInput" class="input-field" placeholder="Type your answer...">
            <button onclick="checkScramble('${data.answer}')" class="btn btn-primary">Check Answer</button>
            <button onclick="loadWordScramble()" class="btn btn-secondary">New Word</button>
            <div id="scrambleFeedback"></div>
        </div>
    `;
}

function checkScramble(correctAnswer) {
    const userAnswer = document.getElementById('scrambleInput').value.trim();
    const feedback = document.getElementById('scrambleFeedback');
    
    if (userAnswer === correctAnswer) {
        feedback.innerHTML = '<p class="success">🎉 Correct! You unscrambled it!</p>';
        setTimeout(loadWordScramble, 2000);
    } else {
        feedback.innerHTML = '<p class="error">❌ Try again! Think about the letters...</p>';
    }
}

// Fill in the Blank
async function loadFillInBlank() {
    try {
        const response = await fetch(`/api/games/fill-blank/${currentCategory}`);
        const data = await response.json();
        
        displayFillInBlank(data);
    } catch (error) {
        console.error('Error loading fill in blank:', error);
    }
}

function displayFillInBlank(data) {
    const gameContent = document.getElementById('gameContent');
    
    gameContent.innerHTML = `
        <div class="fillblank-container">
            <h2>Fill in the Blank! 📝</h2>
            <div class="sentence-box">
                <h3>${data.sentence.replace('____', '<span class="blank">____</span>')}</h3>
            </div>
            <p class="hint">💡 Hint: ${data.hint}</p>
            <div class="options-grid">
                ${data.options.map(opt => `
                    <button class="option-btn" onclick="checkBlank('${opt}', '${data.answer}')">${opt}</button>
                `).join('')}
            </div>
            <button onclick="loadFillInBlank()" class="btn btn-secondary" style="margin-top: 20px;">New Sentence</button>
            <div id="blankFeedback"></div>
        </div>
    `;
}

function checkBlank(userAnswer, correctAnswer) {
    const feedback = document.getElementById('blankFeedback');
    
    if (userAnswer === correctAnswer) {
        feedback.innerHTML = '<p class="success">🎉 Perfect! You got it!</p>';
        setTimeout(loadFillInBlank, 2000);
    } else {
        feedback.innerHTML = `<p class="error">❌ Not quite! The answer is: ${correctAnswer}</p>`;
        setTimeout(() => {
            feedback.innerHTML = '';
        }, 2000);
    }
}

// Utility functions
function showFeedback(message, isSuccess) {
    const feedbackDiv = document.getElementById('matchingFeedback') || 
                       document.getElementById('scrambleFeedback') ||
                       document.getElementById('blankFeedback');
    
    if (feedbackDiv) {
        feedbackDiv.innerHTML = `<p class="${isSuccess ? 'success' : 'error'}">${message}</p>`;
        setTimeout(() => {
            feedbackDiv.innerHTML = '';
        }, 2000);
    }
}

function backToMenu() {
    document.querySelector('.games-menu').style.display = 'grid';
    document.getElementById('gameArea').style.display = 'none';
    document.getElementById('categorySelection').style.display = 'block';
    document.getElementById('gameContent').style.display = 'none';
    document.getElementById('gameContent').innerHTML = '';
}

function capitalizeFirst(str) {
    return str.charAt(0).toUpperCase() + str.slice(1);
}
