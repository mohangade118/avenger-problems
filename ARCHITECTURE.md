# Data Flow & Architecture Diagram

## Complete Data Flow

```
┌─────────────────────────────────────────────────────────────────────┐
│                          USER INTERACTION                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  ┌──────────────┐     ┌──────────────┐     ┌─────────────────┐    │
│  │   Upload     │────→│   Select     │────→│  Click Send     │    │
│  │   Image      │     │   Message    │     │    Button       │    │
│  └──────────────┘     └──────────────┘     └─────────────────┘    │
│                                                       │              │
│                                                       ↓              │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                         FRONTEND (App.js)                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  handleSubmit()                                                     │
│  {                                                                  │
│    1. setLoading(true)          ─→ Show loading spinner            │
│    2. Create FormData                                               │
│       - Add image file                                              │
│       - Add text message                                            │
│    3. POST to localhost:8000/process-image                         │
│  }                                                                  │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ↓
                        ┌──────────────────┐
                        │   API REQUEST    │
                        │    (FormData)    │
                        └──────────────────┘
                                    │
                                    ↓
┌─────────────────────────────────────────────────────────────────────┐
│                        BACKEND (app.py)                              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  process-image endpoint:                                            │
│  {                                                                  │
│    1. Extract image from request                                   │
│    2. Use image_reader.py to read image                           │
│    3. Use finder.py to extract grid and find words                │
│    4. Create response object with:                                │
│       {                                                             │
│         grid: {                                                    │
│           data: [[A,B,C,...], ...],                               │
│           rows: 17,                                                │
│           columns: 20                                              │
│         },                                                          │
│         words: {                                                   │
│           found: ["IRONMAN", "THOR", ...],                        │
│           positions: {                                             │
│             "IRONMAN": [[9,13], [8,14], ...],                     │
│             "THOR": [[4,9], [5,9], ...],                          │
│             ...                                                    │
│           },                                                        │
│           total_found: 8,                                          │
│           total_searched: 24,                                      │
│           found_percentage: 33.33                                  │
│         }                                                           │
│       }                                                             │
│    5. Return JSON response                                         │
│  }                                                                  │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ↓
                        ┌──────────────────┐
                        │   API RESPONSE   │
                        │    (JSON)        │
                        └──────────────────┘
                                    │
                                    ↓
┌─────────────────────────────────────────────────────────────────────┐
│                    FRONTEND (Response Handler)                       │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  handleSubmit() continued:                                          │
│  {                                                                  │
│    4. Receive JSON response as 'data'                              │
│    5. setResponseObject(data)       ← Store for WordSearchGrid    │
│    6. setResponse(JSON.stringify)   ← Store for JSON display      │
│    7. setLoading(false)             ← Hide spinner                │
│  }                                                                  │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ↓
┌─────────────────────────────────────────────────────────────────────┐
│                      CONDITIONAL RENDERING                           │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  if (responseObject && responseObject.grid && responseObject.words) │
│  {                                                                  │
│    → Render <WordSearchGrid response={responseObject} />           │
│  }                                                                  │
│                                                                      │
│  Always render:                                                     │
│  {                                                                  │
│    → <pre className="response-box">{response}</pre>                │
│  }                                                                  │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ↓
┌─────────────────────────────────────────────────────────────────────┐
│                    WordSearchGrid Component                          │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  Receives: response = {                                             │
│    grid: { data: [...], rows: X, columns: Y },                    │
│    words: { found: [...], positions: {...}, ... }                 │
│  }                                                                  │
│                                                                      │
│  Processing:                                                        │
│  {                                                                  │
│    1. Guard: Check response has grid & words                       │
│    2. Initialize color palette (10 colors)                         │
│    3. Create colorMap: word → color                                │
│    4. Create positionsMap: [row-col] → [words...]                 │
│    5. Extract grid data, rows, columns                             │
│  }                                                                  │
│                                                                      │
│  Rendering Sections:                                                │
│  ┌─────────────────────────────────────────────────────────────┐  │
│  │ 1. Header Section                                           │  │
│  │    - Title: "🔍 Word Search Grid - Avengers Edition"        │  │
│  │    - Stats: Found X out of Y words (Z%)                     │  │
│  ├─────────────────────────────────────────────────────────────┤  │
│  │ 2. Grid Section                                             │  │
│  │    - CSS Grid layout with dynamic columns                   │  │
│  │    - Each cell:                                             │  │
│  │      * Display letter                                       │  │
│  │      * Check if in positionsMap                             │  │
│  │      * Apply color from colorMap if found                   │  │
│  │      * Add hover tooltip with word names                    │  │
│  ├─────────────────────────────────────────────────────────────┤  │
│  │ 3. Legend Section                                           │  │
│  │    - Display all found words                                │  │
│  │    - Show color for each word                               │  │
│  │    - Grid layout (auto-responsive)                          │  │
│  ├─────────────────────────────────────────────────────────────┤  │
│  │ 4. Statistics Section                                       │  │
│  │    - Found Words count                                      │  │
│  │    - Total Words searched                                   │  │
│  │    - Success Percentage                                     │  │
│  │    - Grid Size (rows × columns)                             │  │
│  └─────────────────────────────────────────────────────────────┘  │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ↓
┌─────────────────────────────────────────────────────────────────────┐
│                      USER SEES RESULTS                               │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  ✨ Beautiful word search grid display                               │
│  ✨ Color-coded found words                                          │
│  ✨ Interactive hover effects                                        │
│  ✨ Statistics dashboard                                             │
│  ✨ Responsive on all devices                                        │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

## Component Architecture

```
┌──────────────────────────────────────────────────────────┐
│                      APP.JS                              │
│  (Main Component)                                        │
├──────────────────────────────────────────────────────────┤
│                                                          │
│  State Management:                                       │
│  • text: string                                          │
│  • image: File                                           │
│  • imagePreview: base64                                  │
│  • response: JSON string                                 │
│  • responseObject: object (NEW)                          │
│  • loading: boolean                                      │
│                                                          │
│  Methods:                                                │
│  • handleImageChange()                                   │
│  • handleSubmit()                                        │
│                                                          │
│  Children:                                               │
│  └─ Upload Form Card                                    │
│  └─ Response Display (JSON)                             │
│  └─ WordSearchGrid (Conditional)                        │
│                                                          │
└──────────────────────────────────────────────────────────┘
                          ↓
        ┌─────────────────────────────────────┐
        │    WORDSEARCHGRID.JS                │
        │    (New Component)                  │
        ├─────────────────────────────────────┤
        │ Props:                              │
        │ • response: {                       │
        │     grid: {...},                   │
        │     words: {...}                   │
        │   }                                 │
        │                                     │
        │ Internal State:                     │
        │ • colors: array(10)                 │
        │ • colorMap: Object                  │
        │ • wordPositionsMap: Object          │
        │                                     │
        │ Renders:                            │
        │ ├─ Header Section                  │
        │ ├─ Grid Section                    │
        │ ├─ Legend Section                  │
        │ └─ Statistics Section               │
        │                                     │
        └─────────────────────────────────────┘
                        ↓
        ┌─────────────────────────────────────┐
        │    WORDSEARCHGRID.CSS               │
        │    (Styling Layer)                  │
        ├─────────────────────────────────────┤
        │ • word-search-container             │
        │ • word-grid (CSS Grid)              │
        │ • grid-cell                         │
        │ • legend-section                    │
        │ • stats-section                     │
        │ • Media queries (3 breakpoints)     │
        │ • Animations & transitions          │
        │                                     │
        └─────────────────────────────────────┘
```

## State Flow Diagram

```
Component Mount
     ↓
┌─────────────────────────────────────────┐
│ Initial State:                          │
│ • text: ""                              │
│ • image: null                           │
│ • imagePreview: null                    │
│ • response: ""                          │
│ • responseObject: null                  │
│ • loading: false                        │
└─────────────────────────────────────────┘
     ↓
User selects image
     ↓
┌─────────────────────────────────────────┐
│ handleImageChange():                    │
│ • image = selected file                 │
│ • imagePreview = base64 data            │
└─────────────────────────────────────────┘
     ↓
User clicks Send
     ↓
┌─────────────────────────────────────────┐
│ handleSubmit():                         │
│ • loading = true (show spinner)         │
│ • response = ""                         │
│ • responseObject = null                 │
└─────────────────────────────────────────┘
     ↓
API Processing
     ↓
Response Received
     ↓
┌─────────────────────────────────────────┐
│ Response Handler:                       │
│ • responseObject = data (grid + words)  │
│ • response = JSON.stringify(data)       │
│ • loading = false (hide spinner)        │
└─────────────────────────────────────────┘
     ↓
Conditional Rendering
     ↓
┌─────────────────────────────────────────┐
│ Render:                                 │
│ IF responseObject has grid && words:    │
│ ├─ <WordSearchGrid /> renders          │
│ │  (displays grid, legend, stats)      │
│ │                                       │
│ IF response is not empty:              │
│ ├─ <pre> renders JSON response         │
│                                         │
└─────────────────────────────────────────┘
     ↓
User sees both:
• Visual word search grid
• JSON response data
```

## Props Flow

```
App.js
  ↓
  response = responseObject
  ↓
WordSearchGrid
  ↓
  Props received:
  {
    response: {
      grid: {
        data: [[...]], 
        rows: int, 
        columns: int
      },
      words: {
        found: [...],
        positions: {...},
        total_found: int,
        total_searched: int,
        found_percentage: float
      }
    }
  }
  ↓
  Component processes and renders
  ↓
  Output: Visual word search display
```

## Data Transformation Pipeline

```
Raw API Response
     ↓
┌──────────────────────────────────┐
│ Extract Grid Data:               │
│ • data: 2D array of letters      │
│ • rows: integer                  │
│ • columns: integer               │
└──────────────────────────────────┘
     ↓
┌──────────────────────────────────┐
│ Map Words to Colors:             │
│ For each word in found:          │
│   word → colors[index % 10]      │
└──────────────────────────────────┘
     ↓
┌──────────────────────────────────┐
│ Create Position Map:             │
│ For each word:                   │
│   For each position:             │
│     [row-col] → word             │
└──────────────────────────────────┘
     ↓
┌──────────────────────────────────┐
│ Render Grid:                     │
│ For each cell:                   │
│   If in positionMap:             │
│     Apply color                  │
│   Render cell                    │
└──────────────────────────────────┘
     ↓
┌──────────────────────────────────┐
│ Render Legend:                   │
│ For each word:                   │
│   word + color                   │
└──────────────────────────────────┘
     ↓
┌──────────────────────────────────┐
│ Render Statistics:               │
│ • total_found                    │
│ • total_searched                 │
│ • found_percentage               │
│ • rows × columns                 │
└──────────────────────────────────┘
     ↓
Visual Output Ready
```

---

This diagram shows the complete data flow from user interaction to final visual output, making it clear how data moves through the application and how the components interact.

