# Nepali Language AI Tutor

An interactive, AI-powered web application for teaching Nepali language to children. Designed for Nepali parents in the USA who want their kids to learn Nepali in a fun and engaging way.

## Features

- 🎯 **Interactive Lessons**: Learn Nepali alphabet, numbers, words, and phrases
- 🤖 **AI Tutor**: Conversational AI assistant that helps with learning
- 🎤 **Voice Learning**: Speech recognition and text-to-speech for pronunciation practice
- 🎮 **Fun Games**: Interactive games to reinforce learning
- 📊 **Progress Tracking**: Monitor learning progress
- 🌐 **Offline-First**: Works without constant internet connection (after initial setup)

## Target Audience

Children (ages 5-12) learning Nepali, with content designed to be engaging and age-appropriate.

## Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: HTML, CSS, JavaScript
- **AI**: OpenAI API with Nepali language optimization
- **Voice**: Web Speech API + gTTS
- **Database**: SQLite

## Setup Instructions

### Prerequisites

- Python 3.9 or higher
- OpenAI API key (get one at https://platform.openai.com)

### Installation

1. Clone the repository and navigate to the directory:
```bash
cd nepali-tutor
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

5. Run the application:
```bash
python main.py
```

6. Open your browser and visit:
```
http://localhost:8000
```

## Project Structure

```
nepali-tutor/
├── main.py                 # Application entry point
├── app/
│   ├── api/               # API routes
│   ├── models/            # Database models
│   ├── services/          # Business logic
│   └── config.py          # Configuration
├── static/                # CSS, JS, images
├── templates/             # HTML templates
├── content/               # Learning content (lessons, vocabulary)
└── requirements.txt       # Python dependencies
```

## Future Enhancements

- Mobile app (iOS/Android)
- Offline mode with cached lessons
- Multiplayer games
- Parent dashboard
- Subscription management
- More advanced lessons and cultural content

## License

Proprietary - All rights reserved
