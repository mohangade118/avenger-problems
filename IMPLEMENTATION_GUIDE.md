# Word Search Grid Finder - Implementation Guide

## Project Overview

This is a full-stack application that processes word search puzzle images and identifies hidden words. The system uses:
- **Backend**: Python Flask API with Groq AI integration
- **Frontend**: React.js for displaying the word search grid with highlighted words
- **Containerization**: Docker and Docker Compose for easy deployment

## Architecture

### Backend (`backend/`)

#### Files:
- `app.py` - Main Flask application
- `config.py` - Configuration and constants
- `customComponents/finder.py` - Core word-finding algorithm
- `customComponents/grouk.py` - Groq AI integration for grid extraction
- `customComponents/image_reader.py` - Image processing utilities

#### Key Features:
1. **Image Processing**: Extracts and validates image uploads
2. **OCR/Grid Extraction**: Uses Groq's vision capabilities to extract letter grids from images
3. **Word Finding**: Implements sophisticated word-finding algorithm that:
   - Searches in all 8 directions (horizontal, vertical, diagonal)
   - Finds both forward and backward occurrences
   - Returns exact positions of found words
4. **API Response**: Returns structured JSON with grid data and word positions

### Frontend (`frontend/`)

#### Key Components:
- `App.js` - Main component handling file uploads and API calls
- `WordSearchGrid.js` - Component that displays the word search grid with highlighting
- `WordSearchGrid.css` - Styling with gradient backgrounds and animations

#### Features:
1. **File Upload**: Accepts image files and optional text input
2. **Image Preview**: Shows uploaded image before processing
3. **Grid Visualization**: Displays the extracted letter grid
4. **Word Highlighting**: Colors each found word with a unique color
5. **Statistics Panel**: Shows success rate, grid size, and word count
6. **Legend**: Lists all found words with their colors
7. **Responsive Design**: Works on desktop, tablet, and mobile devices

## API Endpoints

### POST `/process-image`

**Request:**
```
Content-Type: multipart/form-data
- image: File (required)
- text: String (optional)
```

**Response:**
```json
{
  "success": true,
  "message": "Image processed successfully",
  "image": {
    "filename": "puzzle.jpg",
    "content_type": "image/jpeg"
  },
  "grid": {
    "data": [
      ["A", "B", "C"],
      ["D", "E", "F"],
      ["G", "H", "I"]
    ],
    "rows": 3,
    "columns": 3
  },
  "words": {
    "found": ["ABC", "DEF"],
    "positions": {
      "ABC": [[0, 0], [0, 1], [0, 2]],
      "DEF": [[1, 0], [1, 1], [1, 2]]
    },
    "total_found": 2,
    "total_searched": 24,
    "found_percentage": 8.33
  }
}
```

## Configuration

### Environment Variables (`.env`)

```
GROQ_API_KEY=your_api_key_here
GROQ_MODEL=meta-llama/llama-4-scout-17b-16e-instruct
```

### Default Word List

The application searches for Avengers-themed words by default:
```
IRONMAN, THOR, HULK, CAPTAINAMERICA, BLACKWIDOW, HAWKEYE, 
VISION, SCARLETWITCH, FALCON, WINTERSOLIDER, DOCTORSTRANGE, 
SPIDERMAN, BLACKPANTHER, ANTMAN, WASP, STARLORD, GAMORA, 
ROCKET, GROOT, DRAX, MANTIS, NEBULA, LOKI, THANOS
```

## Deployment

### Docker Compose

Run the entire application stack:

```bash
docker-compose up --build
```

This will:
1. Build and start the Backend service on `http://localhost:8000`
2. Build and start the Frontend service on `http://localhost:3000`

### Services

- **Backend**: Flask API server
  - Port: 8000
  - CORS enabled for localhost:3000
  
- **Frontend**: React development server
  - Port: 3000
  - Connects to backend at http://localhost:8000

## Development

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
python app.py
```

### Frontend Setup

```bash
cd frontend
npm install
npm start
```

## Core Algorithm - Word Finding

The word finder searches in 8 directions:

1. **Horizontal Right** → (row, col+1)
2. **Horizontal Left** ← (row, col-1)
3. **Vertical Down** ↓ (row+1, col)
4. **Vertical Up** ↑ (row-1, col)
5. **Diagonal Down-Right** ↘ (row+1, col+1)
6. **Diagonal Down-Left** ↙ (row+1, col-1)
7. **Diagonal Up-Right** ↗ (row-1, col+1)
8. **Diagonal Up-Left** ↖ (row-1, col-1)

### Algorithm Steps:

1. Load the word list from configuration
2. Normalize grid (convert to uppercase, remove spaces)
3. For each word in the word list:
   - For each position in the grid:
     - For each of 8 directions:
       - Check if word matches starting from that position
       - If match found, record position coordinates
4. Return all matches with their positions

## Frontend Display

### WordSearchGrid Component

The component receives the API response and:

1. **Validates Input**: Checks for required grid and words data
2. **Creates Color Map**: Assigns unique colors to each found word
3. **Renders Grid**: Creates a CSS Grid with letter cells
4. **Highlights Words**: Colors cells based on word positions
5. **Shows Legend**: Displays found words with their colors
6. **Shows Statistics**: Displays success rate and grid info

### Color Highlighting

- 10 distinct colors are assigned to found words
- Colors cycle through the list if more than 10 words found
- Each cell can display which word it belongs to on hover
- Highlighted cells have enhanced visual effects (scale, shadow)

## Example Usage

### Step 1: Upload Image
- Select a word search puzzle image
- Click "Send" button

### Step 2: Processing
- Backend extracts the grid using vision AI
- Searches for all configured words
- Returns results with positions

### Step 3: Display Results
- Frontend renders the colored grid
- Shows which words were found
- Displays success statistics

## Styling & UI

### Features:
- **Gradient Background**: Purple gradient (667eea to 764ba2)
- **Glassmorphism**: Semi-transparent cards with backdrop blur
- **Responsive Grid**: Adapts to screen size
- **Animations**: Smooth transitions and hover effects
- **Print-Friendly**: Optimized styles for printing

### Responsive Breakpoints:
- **Desktop**: Full-size grid with large cells
- **Tablet** (≤768px): Adjusted grid size
- **Mobile** (≤480px): Single-column layout, smaller cells

## Error Handling

### Backend:
- Validates image file type (jpg, jpeg, png, gif, webp)
- Handles missing files or empty grids
- Returns descriptive error messages
- Logs errors for debugging

### Frontend:
- Handles network errors gracefully
- Shows loading states
- Validates input before submission
- Displays user-friendly error messages

## Performance Considerations

1. **Grid Extraction**: Uses vision AI (Groq) for accurate extraction
2. **Word Finding**: Optimized linear search algorithm O(m*n*8) complexity
3. **Frontend Rendering**: Efficient React component with memoization
4. **Image Processing**: Validates and processes images server-side

## Testing

### Manual Testing:
1. Test with various word search puzzle images
2. Verify grid extraction accuracy
3. Check word finding for all directions
4. Validate highlighting colors
5. Test responsive design on different devices
6. Check accessibility features

### Test Cases:
- Single word finding
- Multiple words
- Words in all directions
- Edge cases (words at grid boundaries)
- Invalid images
- Empty grids

## Troubleshooting

### Grid Extraction Issues:
- Ensure image quality is good
- Try different image formats (PNG usually works best)
- Check Groq API key is valid and active

### Word Not Found:
- Verify word is in the configuration
- Check for spelling variations
- Ensure word is actually in the grid
- Try with different case (algorithm handles uppercase)

### Frontend Display Issues:
- Clear browser cache
- Check console for JavaScript errors
- Verify backend API is running
- Check CORS settings if accessing from different origin

## Future Enhancements

1. **Custom Word Lists**: Allow users to provide their own word lists
2. **Multiple Puzzle Types**: Support other puzzle formats
3. **User Accounts**: Save and track solved puzzles
4. **Leaderboard**: Track best performers
5. **Hint System**: Provide hints for words not found
6. **Difficulty Levels**: Rate puzzle difficulty
7. **Mobile App**: Native mobile application
8. **Offline Mode**: Work without internet connection

## Dependencies

### Backend:
- Flask - Web framework
- python-dotenv - Environment variable management
- Groq - AI/Vision API
- Pillow - Image processing
- requests - HTTP client

### Frontend:
- React - UI framework
- CSS3 - Styling with gradients and animations

## License

This project is part of the Avengers-themed word search game collection.

## Contact

For questions or issues, please refer to the project repository or contact the development team.

