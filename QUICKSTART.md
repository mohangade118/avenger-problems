# Quick Start Guide - Word Search Grid Finder

## 🚀 Get Running in 5 Minutes

### Prerequisites
- Node.js 14+ 
- Python 3.8+
- Groq API key (free from [console.groq.com](https://console.groq.com))

---

## ⚡ Super Quick Start (Docker)

If you have Docker installed:

```bash
# Clone/navigate to project
cd avenger-problems

# Set your API key
# Edit docker-compose.yml or create .env file in backend/
# Add: GROQ_API_KEY=your_key_here

# Start everything
docker-compose up --build

# Open browser
# http://localhost:3000
```

**That's it!** The application is now running.

---

## 🔧 Manual Setup (5 steps)

### Step 1: Get API Key (2 minutes)

1. Visit [console.groq.com](https://console.groq.com)
2. Sign up/Login
3. Create API key
4. Copy the key

### Step 2: Backend Setup (1 minute)

```bash
cd backend

# Create environment file
cat > .env << EOF
GROQ_API_KEY=your_key_here
EOF

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Frontend Setup (1 minute)

```bash
cd frontend
npm install
```

### Step 4: Start Backend (Terminal 1)

```bash
cd backend
python app.py
```

Expected output:
```
INFO:     Started server process
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 5: Start Frontend (Terminal 2)

```bash
cd frontend
npm start
```

Expected output:
```
Compiled successfully!
webpack compiled with ... warning
```

Browser will open to **http://localhost:3000**

---

## 📝 Using the Application

### 1. Upload a Word Search Image

```
1. Enter a message (any text)
2. Click file input
3. Select a word search puzzle image (.jpg, .png, etc.)
4. Click "Send" button
```

### 2. View Results

The application will:
1. Extract the grid from your image (via AI)
2. Find all Avengers-related words
3. Display the grid with colors
4. Show statistics and legend

### 3. See the Word Search Grid

The grid displays:
- **Letters**: All letters from the puzzle
- **Colors**: Each found word has a unique color
- **Legend**: Lists all found words
- **Statistics**: Shows success rate and grid size

---

## 🧪 Quick Test

No image? Use this curl command to test:

```bash
# Create a test image (or use any .jpg/.png you have)
curl -X POST http://localhost:8000/process-image \
  -F "image=@test_image.jpg"
```

Expected response:
```json
{
  "success": true,
  "grid": {
    "data": [["A", "B", "C", ...], ...],
    "rows": 17,
    "columns": 20
  },
  "words": {
    "found": ["IRONMAN", "THOR", ...],
    "positions": {...},
    "total_found": 8,
    "total_searched": 24,
    "found_percentage": 33.33
  }
}
```

---

## 🔍 What Gets Searched

By default, these Avengers words are searched:

```
IRONMAN          THOR             HULK
CAPTAINAMERICA   BLACKWIDOW       HAWKEYE
VISION           SCARLETWITCH     FALCON
WINTERSOLDIER    DOCTORSTRANGE    SPIDERMAN
BLACKPANTHER     ANTMAN           WASP
STARLORD         GAMORA           ROCKET
GROOT            DRAX             MANTIS
NEBULA           LOKI             THANOS
```

---

## 📁 Project Structure

```
backend/          ← Python API Server (port 8000)
frontend/         ← React App (port 3000)
docker-compose.yml ← Run both together
```

---

## 🆘 Troubleshooting

### "API Key is required"
```
✅ Set GROQ_API_KEY in backend/.env
✅ Make sure key has quotes: GROQ_API_KEY="your_key"
✅ Restart backend
```

### "Cannot POST /process-image"
```
✅ Backend not running? Start it: python app.py
✅ Check port 8000 is free
✅ Verify API is responding: curl http://localhost:8000/health
```

### "Grid not showing"
```
✅ Check browser console (F12)
✅ Verify image was processed (check Network tab)
✅ Look for errors in backend logs
```

### "Image not uploading"
```
✅ File must be: .jpg, .png, .gif, or .webp
✅ File size < ~10MB recommended
✅ Clear browser cache (Ctrl+Shift+Del)
```

### Ports already in use
```
# Change port in backend
python -m uvicorn app:app --host 0.0.0.0 --port 8001

# Change port in frontend
PORT=3001 npm start
```

---

## 📚 Full Documentation

For more details, see:

- **Setup Issues**: `DEVELOPER_CHECKLIST.md`
- **Technical Details**: `IMPLEMENTATION_GUIDE.md`
- **Project Files**: `PROJECT_STRUCTURE.md`
- **Testing**: `TESTING_VALIDATION_GUIDE.md`
- **Demo**: `WORD_SEARCH_DISPLAY.html` (open in browser)

---

## 🎯 Common Tasks

### Change Word List

Edit `backend/config.py`:

```python
DEFAULT_WORD_LIST = "CUSTOM,WORD,LIST,HERE"
```

Or send custom list with request:

```bash
curl -X POST http://localhost:8000/process-image \
  -F "image=@puzzle.jpg" \
  -F "word_list=CUSTOM,WORDS,HERE"
```

### Test Without Real Image

Open `WORD_SEARCH_DISPLAY.html` in browser - it shows a demo grid with sample data.

### Check Backend Health

```bash
curl http://localhost:8000/health
# Response: {"status": "healthy", "version": "1.0.0"}
```

### View API Documentation

Open: **http://localhost:8000/docs**

Interactive API docs with test interface.

---

## 🔑 API Response Example

```json
{
  "success": true,
  "image": {
    "filename": "puzzle.jpg",
    "content_type": "image/jpeg"
  },
  "grid": {
    "data": [
      ["I", "R", "O", "N", ...],
      ["T", "H", "O", "R", ...],
      ...
    ],
    "rows": 17,
    "columns": 20
  },
  "words": {
    "found": ["IRONMAN", "THOR", "HULK"],
    "positions": {
      "IRONMAN": [[0, 0], [0, 1], [0, 2], ...],
      "THOR": [[1, 0], [1, 1], [1, 2], ...]
    },
    "total_found": 3,
    "total_searched": 24,
    "found_percentage": 12.5
  }
}
```

---

## ✅ Verification Checklist

After setup, verify everything works:

- [ ] Backend running at http://localhost:8000
- [ ] Frontend running at http://localhost:3000
- [ ] Health check works: `curl http://localhost:8000/health`
- [ ] API docs accessible: http://localhost:8000/docs
- [ ] Can upload image from UI
- [ ] Grid displays with colors
- [ ] Legend shows found words
- [ ] Statistics display correct values

---

## 🚀 Next Steps

1. **Explore**: Play with different word search images
2. **Customize**: Edit word list in `config.py`
3. **Integrate**: Embed in your own application
4. **Deploy**: Use Docker for production
5. **Extend**: Add features from `IMPLEMENTATION_GUIDE.md`

---

## 📞 Support

**Issue**: Check `DEVELOPER_CHECKLIST.md` - Debugging section

**Question**: Review `IMPLEMENTATION_GUIDE.md` - Architecture section

**Testing**: See `TESTING_VALIDATION_GUIDE.md`

**Example**: Open `WORD_SEARCH_DISPLAY.html` in browser

---

## 🎉 You're Ready!

You now have a fully functional word search puzzle solver!

```
User uploads image
        ↓
AI extracts letter grid
        ↓
Algorithm finds hidden words
        ↓
Grid displays with highlighting
        ↓
Done! 🎊
```

---

**Last Updated**: February 28, 2026  
**Time to Setup**: ~5 minutes  
**Difficulty**: Beginner-Friendly ✅

