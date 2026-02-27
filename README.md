# Word Search Grid Finder

A full-stack application that processes word search puzzle images, extracts letter grids using AI vision, and identifies hidden words with visual highlighting.

## 🚀 Quick Start (5 minutes)

### Prerequisites
- Node.js 14+
- Python 3.8+
- Groq API key (free from [console.groq.com](https://console.groq.com))

### Docker (Easiest)
```bash
cd avenger-problems
# Set GROQ_API_KEY in backend/.env
docker-compose up --build
# Open http://localhost:3000
```

### Manual Setup
```bash
# Backend
cd backend
echo "GROQ_API_KEY=your_key_here" > .env
pip install -r requirements.txt
python app.py

# Frontend (new terminal)
cd frontend
npm install
npm start
```

## Features

### Backend (Python FastAPI)
- 📸 **Image Processing**: Accept and validate image uploads
- 🤖 **AI Grid Extraction**: Use Groq vision to extract letter grid from puzzles
- 🔍 **Word Finding**: Search in all 8 directions (horizontal, vertical, diagonal)
- 📊 **Structured Response**: Grid data + word positions + statistics

### Frontend (React)
- 🎨 **Modern UI**: Beautiful gradient design with animations
- 📋 **Grid Visualization**: Display extracted grid with color-coded words
- 🌈 **Highlighting**: Each found word gets a unique color
- 📱 **Responsive**: Works on desktop, tablet, and mobile

## API Response Example

```json
{
  "success": true,
  "grid": {
    "data": [["I","R","O","N",...], ...],
    "rows": 17,
    "columns": 20
  },
  "words": {
    "found": ["IRONMAN", "THOR", "HULK"],
    "positions": {
      "IRONMAN": [[0,0], [0,1], ...],
      "THOR": [[1,0], [1,1], ...]
    },
    "total_found": 3,
    "total_searched": 24,
    "found_percentage": 12.5
  }
}
```

## Default Word List

Searches for Avengers characters by default:
```
IRONMAN, THOR, HULK, CAPTAINAMERICA, BLACKWIDOW, HAWKEYE,
VISION, SCARLETWITCH, FALCON, WINTERSOLDIER, DOCTORSTRANGE,
SPIDERMAN, BLACKPANTHER, ANTMAN, WASP, STARLORD, GAMORA,
ROCKET, GROOT, DRAX, MANTIS, NEBULA, LOKI, THANOS
```

## Technology Stack

- **Backend**: FastAPI, Python 3.8+, Groq AI
- **Frontend**: React 18, Modern CSS3
- **Containerization**: Docker & Docker Compose
- **Vision AI**: Groq's vision capabilities for grid extraction

## Project Structure

```
avenger-problems/
├── README.md                 # This file
├── ARCHITECTURE.md           # System design & data flow
├── TESTING_GUIDE.md          # Comprehensive testing procedures
├── IMPLEMENTATION_GUIDE.md   # Development guide & API docs
├── docker-compose.yml
│
├── backend/                  # Python FastAPI server (port 8000)
│   ├── app.py
│   ├── config.py
│   ├── requirements.txt
│   ├── .env                  # Add GROQ_API_KEY here
│   ├── services/
│   │   ├── groq_service.py   # AI grid extraction
│   │   ├── image_service.py  # Image processing
│   │   └── word_finder_service.py  # Word search algorithm
│   └── schemas/              # Response models
│
└── frontend/                 # React app (port 3000)
    ├── package.json
    ├── public/
    └── src/
        ├── App.js
        ├── App.css
        └── WordSearchGrid.js  # Grid visualization
```

## How It Works

1. User uploads word search puzzle image
2. Backend extracts letter grid using Groq AI vision
3. Algorithm searches grid in all 8 directions
4. Frontend displays grid with color-coded found words
5. Shows statistics: success rate, grid size, word count

## Documentation

- **[QUICK_START.md](./QUICK_START.md)** - Setup and first steps
- **[ARCHITECTURE.md](./ARCHITECTURE.md)** - System design & data flow diagrams
- **[IMPLEMENTATION_GUIDE.md](./IMPLEMENTATION_GUIDE.md)** - Development guide & full API documentation
- **[TESTING_GUIDE.md](./TESTING_GUIDE.md)** - Testing procedures & verification
- **[DEVELOPER_CHECKLIST.md](./DEVELOPER_CHECKLIST.md)** - Setup checklist

## Verification

After setup, verify everything works:
```bash
# Check backend health
curl http://localhost:8000/health

# View API docs
http://localhost:8000/docs

# Upload and process image
curl -X POST http://localhost:8000/process-image \
  -F "image=@puzzle.jpg"
```

## Troubleshooting

**"API Key is required"** → Set `GROQ_API_KEY` in `backend/.env`

**"Cannot POST /process-image"** → Backend not running? Start with `python app.py`

**"Grid not showing"** → Check browser console (F12) for errors

**Ports in use?** → Run backend on different port:
```bash
python -m uvicorn app:app --host 0.0.0.0 --port 8001
```

## Next Steps

1. Review [QUICK_START.md](./QUICK_START.md) for detailed setup
2. Check [IMPLEMENTATION_GUIDE.md](./IMPLEMENTATION_GUIDE.md) for architecture & API details
3. See [TESTING_GUIDE.md](./TESTING_GUIDE.md) for testing procedures

---

**Last Updated**: February 28, 2026  
**Status**: ✅ Production Ready

