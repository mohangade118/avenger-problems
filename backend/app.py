"""
Word Grid Finder API
Main FastAPI application with routes
"""
from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from services.image_service import ImageService
from services.groq_service import GroqService
from services.word_finder_service import WordFinderService
from schemas.response_schemas import ProcessImageResponse
from config import DEFAULT_WORD_LIST
import os

app = FastAPI(
    title="Word Grid Finder API",
    description="Extract alphabets from images and find words in grids",
    version="1.0.0"
)

# Allow frontend calls
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================================
# LEGACY ENDPOINT (kept for backward compatibility)
# ============================================================================

@app.post("/upload")
async def upload(
    text: str = Form(...),
    image: UploadFile = File(...)
):
    """
    Legacy endpoint - kept for backward compatibility

    Args:
        text: Text message from user
        image: Image file to upload

    Returns:
        Acknowledgment message with received data
    """
    return {
        "message": "Hello from Python backend!",
        "received_text": text,
        "image_name": image.filename
    }


# ============================================================================
# MAIN ENDPOINT - Image Processing Pipeline
# ============================================================================

@app.post("/process-image", response_model=ProcessImageResponse)
async def process_image(
    image: UploadFile = File(...),
    word_list: str = Form(default=DEFAULT_WORD_LIST),
    groq_api_key: str = Form(default="")
):
    """
    Complete image processing pipeline:
    1. Convert uploaded image to base64
    2. Extract alphabet grid using Groq Vision
    3. Find words in the grid
    4. Return results as JSON

    Args:
        image: Image file (PNG, JPG, GIF, WebP)
        word_list: Comma-separated words to find (optional, defaults to predefined list)
        groq_api_key: Groq API key (optional, uses GROQ_API_KEY env var if not provided)

    Returns:
        ProcessImageResponse with image, grid, and words data

    Raises:
        HTTPException: If Groq API key is missing or processing fails
    """
    try:
        # Get Groq API key from parameter or environment
        api_key = groq_api_key.strip() if groq_api_key.strip() else os.getenv('GROQ_API_KEY', '')

        if not api_key:
            raise HTTPException(
                status_code=400,
                detail="Groq API key is required. Provide as form parameter 'groq_api_key' or set GROQ_API_KEY environment variable."
            )

        # Step 1: Convert image to base64
        image_content = await image.read()
        base64_result = ImageService.convert_upload_to_base64(image_content, image.filename)

        # Step 2: Extract grid from image using Groq Vision
        groq_service = GroqService(api_key)
        grid_result = groq_service.extract_grid_from_image(
            base64_result["base64"],
            base64_result["content_type"]
        )

        # Step 3: Find words in grid
        words_result = WordFinderService.find_words_in_grid(
            grid_result["grid"],
            word_list
        )

        # Calculate statistics
        total_searched = words_result["total_searched"]
        total_found = words_result["total_found"]
        found_percentage = round((total_found / total_searched * 100), 2) if total_searched > 0 else 0

        # Return complete result
        return ProcessImageResponse(
            success=True,
            image={
                "filename": base64_result["filename"],
                "content_type": base64_result["content_type"],
                "base64": base64_result["base64"]
            },
            grid={
                "data": grid_result["grid"],
                "rows": len(grid_result["grid"]),
                "columns": len(grid_result["grid"][0]) if grid_result["grid"] else 0
            },
            words={
                "found": words_result["found_words"],
                "positions": words_result["all_positions"],
                "total_found": total_found,
                "total_searched": total_searched,
                "found_percentage": found_percentage
            }
        )

    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ============================================================================
# HEALTH CHECK ENDPOINT
# ============================================================================

@app.get("/health")
async def health_check():
    """
    Health check endpoint

    Returns:
        Status and version information
    """
    return {
        "status": "healthy",
        "version": "1.0.0"
    }

