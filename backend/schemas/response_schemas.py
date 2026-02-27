"""
Pydantic models for API responses
"""
from pydantic import BaseModel
from typing import List, Dict, Any, Optional


class ImageResponse(BaseModel):
    """Image response model"""
    filename: str
    content_type: str
    base64: str


class GridResponse(BaseModel):
    """Grid response model"""
    data: List[List[str]]
    rows: int
    columns: int


class WordsResponse(BaseModel):
    """Words response model"""
    found: List[str]
    positions: Dict[str, List[List[int]]]
    total_found: int
    total_searched: int
    found_percentage: float


class ProcessImageResponse(BaseModel):
    """Complete response model for image processing"""
    success: bool
    image: ImageResponse
    grid: GridResponse
    words: WordsResponse


class ErrorResponse(BaseModel):
    """Error response model"""
    success: bool
    error: str

