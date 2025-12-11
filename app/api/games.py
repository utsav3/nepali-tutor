from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import random

router = APIRouter(prefix="/api/games", tags=["games"])


# Quiz data structures
class QuizQuestion(BaseModel):
    question: str
    options: List[str]
    correct_answer: str
    category: str
    hint: Optional[str] = None


class QuizAnswer(BaseModel):
    question_id: int
    user_answer: str


class MatchingPair(BaseModel):
    nepali: str
    english: str


# Predefined quiz questions
QUIZ_QUESTIONS = {
    "numbers": [
        {
            "question": "What is 'five' in Nepali?",
            "options": ["तीन", "पाँच", "सात", "नौ"],
            "correct_answer": "पाँच",
            "hint": "It starts with 'प'"
        },
        {
            "question": "How do you write '3' in Nepali?",
            "options": ["१", "२", "३", "४"],
            "correct_answer": "३",
            "hint": "It looks a bit like a '3'"
        },
        {
            "question": "What number is 'दस'?",
            "options": ["8", "9", "10", "11"],
            "correct_answer": "10",
            "hint": "It's double digits!"
        }
    ],
    "colors": [
        {
            "question": "What color is 'रातो'?",
            "options": ["Blue", "Red", "Green", "Yellow"],
            "correct_answer": "Red",
            "hint": "Think of tomatoes! 🍅"
        },
        {
            "question": "The sky is 'नीलो'. What color is it?",
            "options": ["Blue", "White", "Gray", "Purple"],
            "correct_answer": "Blue",
            "hint": "Look up! ☁️"
        },
        {
            "question": "Grass is 'हरियो'. What color?",
            "options": ["Brown", "Yellow", "Green", "Red"],
            "correct_answer": "Green",
            "hint": "Nature's most common color! 🌿"
        }
    ],
    "family": [
        {
            "question": "What is 'mother' in Nepali?",
            "options": ["बुबा", "आमा", "दाजु", "बहिनी"],
            "correct_answer": "आमा",
            "hint": "The first word most babies say!"
        },
        {
            "question": "'दाजु' means:",
            "options": ["Younger brother", "Older brother", "Father", "Uncle"],
            "correct_answer": "Older brother",
            "hint": "He's older than you!"
        },
        {
            "question": "How do you say 'grandfather'?",
            "options": ["बाजे", "काका", "मामा", "बुबा"],
            "correct_answer": "बाजे",
            "hint": "Your father's father!"
        }
    ],
    "animals": [
        {
            "question": "'कुकुर' is which animal?",
            "options": ["Cat", "Dog", "Bird", "Fish"],
            "correct_answer": "Dog",
            "hint": "Man's best friend! 🐕"
        },
        {
            "question": "What animal is 'हात्ती'?",
            "options": ["Tiger", "Elephant", "Monkey", "Lion"],
            "correct_answer": "Elephant",
            "hint": "The biggest land animal! 🐘"
        },
        {
            "question": "'बाघ' means:",
            "options": ["Bear", "Lion", "Tiger", "Leopard"],
            "correct_answer": "Tiger",
            "hint": "Nepal's national animal! 🐅"
        }
    ],
    "greetings": [
        {
            "question": "How do you say 'Hello' in Nepali?",
            "options": ["धन्यवाद", "नमस्ते", "माफ गर्नुहोस्", "शुभ रात्रि"],
            "correct_answer": "नमस्ते",
            "hint": "You say this with folded hands! 🙏"
        },
        {
            "question": "'धन्यवाद' means:",
            "options": ["Sorry", "Please", "Thank you", "Welcome"],
            "correct_answer": "Thank you",
            "hint": "You say this when someone helps you!"
        }
    ]
}


MATCHING_PAIRS = {
    "numbers": [
        {"nepali": "एक", "english": "one"},
        {"nepali": "दुई", "english": "two"},
        {"nepali": "तीन", "english": "three"},
        {"nepali": "चार", "english": "four"},
        {"nepali": "पाँच", "english": "five"},
        {"nepali": "छ", "english": "six"},
        {"nepali": "सात", "english": "seven"},
        {"nepali": "आठ", "english": "eight"}
    ],
    "colors": [
        {"nepali": "रातो", "english": "red"},
        {"nepali": "नीलो", "english": "blue"},
        {"nepali": "हरियो", "english": "green"},
        {"nepali": "पहेंलो", "english": "yellow"},
        {"nepali": "सेतो", "english": "white"},
        {"nepali": "कालो", "english": "black"}
    ],
    "animals": [
        {"nepali": "कुकुर", "english": "dog"},
        {"nepali": "बिरालो", "english": "cat"},
        {"nepali": "हात्ती", "english": "elephant"},
        {"nepali": "बाघ", "english": "tiger"},
        {"nepali": "चरा", "english": "bird"},
        {"nepali": "माछा", "english": "fish"}
    ],
    "family": [
        {"nepali": "आमा", "english": "mother"},
        {"nepali": "बुबा", "english": "father"},
        {"nepali": "दाजु", "english": "older brother"},
        {"nepali": "दिदी", "english": "older sister"},
        {"nepali": "बाजे", "english": "grandfather"}
    ]
}


@router.get("/quiz/{category}")
async def get_quiz(category: str, num_questions: int = 5):
    """Get a random quiz for a category"""
    if category not in QUIZ_QUESTIONS:
        raise HTTPException(status_code=404, detail=f"No quiz found for category: {category}")
    
    questions = QUIZ_QUESTIONS[category]
    
    # Randomly select questions
    selected = random.sample(questions, min(num_questions, len(questions)))
    
    # Add IDs
    quiz = [{"id": i, **q} for i, q in enumerate(selected)]
    
    return {
        "category": category,
        "total_questions": len(quiz),
        "questions": quiz
    }


@router.post("/quiz/check")
async def check_answer(answer: QuizAnswer):
    """Check if an answer is correct"""
    # In a real app, you'd validate against stored questions
    return {
        "correct": True,  # Simplified for now
        "message": "Great job! 🎉" if True else "Try again! 💪"
    }


@router.get("/matching/{category}")
async def get_matching_game(category: str, num_pairs: int = 6):
    """Get matching pairs game"""
    if category not in MATCHING_PAIRS:
        raise HTTPException(status_code=404, detail=f"No matching game for category: {category}")
    
    pairs = MATCHING_PAIRS[category]
    selected = random.sample(pairs, min(num_pairs, len(pairs)))
    
    # Shuffle for game
    nepali_words = [p["nepali"] for p in selected]
    english_words = [p["english"] for p in selected]
    random.shuffle(english_words)
    
    return {
        "category": category,
        "nepali_words": nepali_words,
        "english_words": english_words,
        "pairs": selected  # For verification
    }


@router.get("/word-scramble/{category}")
async def get_word_scramble(category: str):
    """Get a word scramble game"""
    if category not in MATCHING_PAIRS:
        raise HTTPException(status_code=404, detail=f"No words for category: {category}")
    
    pairs = MATCHING_PAIRS[category]
    word_pair = random.choice(pairs)
    
    # Scramble the Nepali word
    nepali_word = word_pair["nepali"]
    scrambled = ''.join(random.sample(nepali_word, len(nepali_word)))
    
    return {
        "scrambled": scrambled,
        "hint": word_pair["english"],
        "answer": nepali_word,
        "category": category
    }


@router.get("/fill-blank/{category}")
async def get_fill_in_blank(category: str):
    """Get fill in the blank exercise"""
    sentences = {
        "family": [
            {"sentence": "मेरो ____ को नाम सीता हो।", "blank": "आमा", "hint": "mother"},
            {"sentence": "____ धेरै बलियो छन्।", "blank": "बुबा", "hint": "father"},
            {"sentence": "मेरो ____ स्कुल जान्छ।", "blank": "दाजु", "hint": "older brother"}
        ],
        "numbers": [
            {"sentence": "म ____ वर्षको छु।", "blank": "छ", "hint": "six"},
            {"sentence": "मसँग ____ सेब छन्।", "blank": "तीन", "hint": "three"}
        ],
        "colors": [
            {"sentence": "आकाश ____ छ।", "blank": "नीलो", "hint": "blue"},
            {"sentence": "टमाटर ____ हुन्छ।", "blank": "रातो", "hint": "red"}
        ]
    }
    
    if category not in sentences:
        raise HTTPException(status_code=404, detail=f"No exercises for category: {category}")
    
    exercise = random.choice(sentences[category])
    
    return {
        "sentence": exercise["sentence"],
        "hint": exercise["hint"],
        "answer": exercise["blank"],
        "category": category
    }


@router.get("/categories")
async def get_game_categories():
    """Get all available game categories"""
    return {
        "categories": list(QUIZ_QUESTIONS.keys())
    }
