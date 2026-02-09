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
    ],
    "food": [
        {
            "question": "What is 'rice' in Nepali?",
            "options": ["दाल", "भात", "रोटी", "तरकारी"],
            "correct_answer": "भात",
            "hint": "Nepal's main food! 🍚"
        },
        {
            "question": "'पानी' means:",
            "options": ["Milk", "Water", "Juice", "Tea"],
            "correct_answer": "Water",
            "hint": "You drink this every day! 💧"
        },
        {
            "question": "What is 'apple' in Nepali?",
            "options": ["केरा", "स्याउ", "अंगूर", "आँप"],
            "correct_answer": "स्याउ",
            "hint": "It's often red! 🍎"
        },
        {
            "question": "'चिया' is which drink?",
            "options": ["Coffee", "Tea", "Milk", "Soda"],
            "correct_answer": "Tea",
            "hint": "Very popular in Nepal! ☕"
        }
    ],
    "body": [
        {
            "question": "What is 'hand' in Nepali?",
            "options": ["हात", "खुट्टा", "टाउको", "आँखा"],
            "correct_answer": "हात",
            "hint": "You use it to write! ✋"
        },
        {
            "question": "'आँखा' means:",
            "options": ["Nose", "Ear", "Eye", "Mouth"],
            "correct_answer": "Eye",
            "hint": "You see with these! 👁️"
        },
        {
            "question": "What body part is 'खुट्टा'?",
            "options": ["Head", "Arm", "Leg", "Back"],
            "correct_answer": "Leg",
            "hint": "You walk with these! 🦶"
        }
    ],
    "school": [
        {
            "question": "'किताब' means:",
            "options": ["Pen", "Book", "Desk", "Bag"],
            "correct_answer": "Book",
            "hint": "You read this! 📚"
        },
        {
            "question": "What is 'teacher' in Nepali?",
            "options": ["विद्यार्थी", "साथी", "शिक्षक", "कक्षा"],
            "correct_answer": "शिक्षक",
            "hint": "They help you learn! 👨‍🏫"
        },
        {
            "question": "'कलम' is:",
            "options": ["Pencil", "Pen", "Eraser", "Paper"],
            "correct_answer": "Pen",
            "hint": "You write with ink! ✒️"
        }
    ],
    "nature": [
        {
            "question": "What is 'sun' in Nepali?",
            "options": ["चन्द्रमा", "तारा", "घाम", "बादल"],
            "correct_answer": "घाम",
            "hint": "It shines in the day! ☀️"
        },
        {
            "question": "'रूख' means:",
            "options": ["Flower", "Tree", "Grass", "Leaf"],
            "correct_answer": "Tree",
            "hint": "It has branches! 🌳"
        },
        {
            "question": "What is 'rain' in Nepali?",
            "options": ["हिउँ", "वर्षा", "हावा", "आँधी"],
            "correct_answer": "वर्षा",
            "hint": "Water from the sky! 🌧️"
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
        {"nepali": "बाजे", "english": "grandfather"},
        {"nepali": "बज्यै", "english": "grandmother"}
    ],
    "greetings": [
        {"nepali": "नमस्ते", "english": "hello"},
        {"nepali": "धन्यवाद", "english": "thank you"},
        {"nepali": "माफ गर्नुहोस्", "english": "sorry"},
        {"nepali": "शुभ रात्रि", "english": "good night"},
        {"nepali": "शुभ प्रभात", "english": "good morning"},
        {"nepali": "फेरि भेटौंला", "english": "see you again"}
    ],
    "food": [
        {"nepali": "भात", "english": "rice"},
        {"nepali": "दाल", "english": "lentils"},
        {"nepali": "तरकारी", "english": "vegetables"},
        {"nepali": "रोटी", "english": "bread"},
        {"nepali": "पानी", "english": "water"},
        {"nepali": "दूध", "english": "milk"}
    ],
    "body": [
        {"nepali": "हात", "english": "hand"},
        {"nepali": "खुट्टा", "english": "leg"},
        {"nepali": "टाउको", "english": "head"},
        {"nepali": "आँखा", "english": "eye"},
        {"nepali": "नाक", "english": "nose"},
        {"nepali": "कान", "english": "ear"}
    ],
    "school": [
        {"nepali": "किताब", "english": "book"},
        {"nepali": "कलम", "english": "pen"},
        {"nepali": "कापी", "english": "notebook"},
        {"nepali": "शिक्षक", "english": "teacher"},
        {"nepali": "विद्यार्थी", "english": "student"},
        {"nepali": "कक्षा", "english": "classroom"}
    ],
    "nature": [
        {"nepali": "घाम", "english": "sun"},
        {"nepali": "चन्द्रमा", "english": "moon"},
        {"nepali": "तारा", "english": "star"},
        {"nepali": "रूख", "english": "tree"},
        {"nepali": "फूल", "english": "flower"},
        {"nepali": "वर्षा", "english": "rain"}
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
    """Get fill in the blank exercise with multiple choice options"""
    sentences = {
        "family": [
            {"sentence": "मेरो ____ को नाम सीता हो।", "blank": "आमा", "hint": "mother", "options": ["आमा", "बुबा", "दिदी", "बहिनी"]},
            {"sentence": "____ धेरै बलियो छन्।", "blank": "बुबा", "hint": "father", "options": ["बुबा", "आमा", "दाजु", "बाजे"]},
            {"sentence": "मेरो ____ स्कुल जान्छ।", "blank": "दाजु", "hint": "older brother", "options": ["दाजु", "भाइ", "बुबा", "काका"]},
            {"sentence": "मेरी ____ राम्रो गाउँछे।", "blank": "दिदी", "hint": "older sister", "options": ["दिदी", "आमा", "बहिनी", "माइजु"]}
        ],
        "numbers": [
            {"sentence": "म ____ वर्षको छु।", "blank": "छ", "hint": "six", "options": ["छ", "पाँच", "सात", "आठ"]},
            {"sentence": "मसँग ____ सेब छन्।", "blank": "तीन", "hint": "three", "options": ["तीन", "दुई", "चार", "पाँच"]},
            {"sentence": "एक र दुई मिलेर ____ हुन्छ।", "blank": "तीन", "hint": "1+2=?", "options": ["तीन", "चार", "पाँच", "दुई"]},
            {"sentence": "मेरा ____ औंलाहरू छन्।", "blank": "दस", "hint": "ten", "options": ["दस", "पाँच", "आठ", "बीस"]}
        ],
        "colors": [
            {"sentence": "आकाश ____ छ।", "blank": "नीलो", "hint": "blue", "options": ["नीलो", "रातो", "हरियो", "सेतो"]},
            {"sentence": "टमाटर ____ हुन्छ।", "blank": "रातो", "hint": "red", "options": ["रातो", "नीलो", "पहेंलो", "हरियो"]},
            {"sentence": "घाँस ____ हुन्छ।", "blank": "हरियो", "hint": "green", "options": ["हरियो", "खैरो", "नीलो", "पहेंलो"]},
            {"sentence": "सूर्य ____ रङको छ।", "blank": "पहेंलो", "hint": "yellow", "options": ["पहेंलो", "रातो", "सुन्तला", "सेतो"]}
        ],
        "animals": [
            {"sentence": "____ भुक भुक गर्छ।", "blank": "कुकुर", "hint": "dog", "options": ["कुकुर", "बिरालो", "गाई", "बाख्रा"]},
            {"sentence": "____ सबैभन्दा ठूलो जनावर हो।", "blank": "हात्ती", "hint": "elephant", "options": ["हात्ती", "बाघ", "गैंडा", "भालु"]},
            {"sentence": "____ जङ्गलको राजा हो।", "blank": "सिंह", "hint": "lion", "options": ["सिंह", "बाघ", "भालु", "बाँदर"]}
        ]
    }
    
    if category not in sentences:
        raise HTTPException(status_code=404, detail=f"No exercises for category: {category}")
    
    exercise = random.choice(sentences[category])
    
    # Shuffle options
    options = exercise["options"].copy()
    random.shuffle(options)
    
    return {
        "sentence": exercise["sentence"],
        "hint": exercise["hint"],
        "answer": exercise["blank"],
        "options": options,
        "category": category
    }


@router.get("/categories")
async def get_game_categories():
    """Get all available game categories"""
    return {
        "categories": list(QUIZ_QUESTIONS.keys())
    }
