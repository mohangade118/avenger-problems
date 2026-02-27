"""
Configuration and constants for the Word Grid Finder API
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Groq Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = "meta-llama/llama-4-scout-17b-16e-instruct"

# Default word list for word finding
#DEFAULT_WORD_LIST = "WINDOWSILL, DRAINPIPE, HOLLOWPIPE, STUDIO, BATHROOM, CHIMNEY, FOUNDATIONS, GARAGE, TURRET, HATRACK, WELL, ARCADE, BEDROOM, CEILING, SHUTTER, PATIO, STOVE, FIREESCAPE, DRAINPIPE, CORRIDOR, HOLLOWWALL, FLOOR, DORMERWINDOW, OFFICE, KITCHEN, COLONNADE, SITTINGAREA, BEDSTEAD, DOORSTEP, SHUTTER, WALLANCHOR, GUTTER"

# Add word list for avengers grid
DEFAULT_WORD_LIST = "IRONMAN, THOR, HULK, CAPTAINAMERICA, BLACKWIDOW, HAWKEYE, VISION, SCARLETWITCH, FALCON, WINTERSOLDIER, DOCTORSTRANGE, SPIDERMAN, BLACKPANTHER, ANTMAN, WASP, STARLORD, GAMORA, ROCKET, GROOT, DRAX, MANTIS, NEBULA, LOKI, THANOS"
# Image Configuration
CONTENT_TYPE_MAP = {
    'jpg': 'image/jpeg',
    'jpeg': 'image/jpeg',
    'png': 'image/png',
    'gif': 'image/gif',
    'webp': 'image/webp'
}

# Groq Prompt for grid extraction
GRID_EXTRACTION_PROMPT = "Extract the alphabet grid from this image and return it as a raw 2D JSON array: [[\"A\",\"B\",\"C\"],[\"D\",\"E\",\"F\"]]. Maintain the original row and column order. Return only the array, no keys, no markdown, no explanation."

