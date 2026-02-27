"""
Service for image conversion operations
"""
import base64
from config import CONTENT_TYPE_MAP


class ImageService:
    """Service for image conversion operations"""

    @staticmethod
    def convert_upload_to_base64(file_content: bytes, filename: str) -> dict:
        """
        Convert uploaded file to base64

        Args:
            file_content: Raw bytes of the image file
            filename: Name of the file

        Returns:
            Dictionary with base64, content_type, and data_url

        Raises:
            Exception: If conversion fails
        """
        try:
            # Determine content type from file extension
            ext = filename.lower().split('.')[-1]
            content_type = CONTENT_TYPE_MAP.get(ext, 'image/jpeg')

            # Convert to base64
            base64_string = base64.b64encode(file_content).decode('utf-8')

            return {
                "base64": base64_string,
                "content_type": content_type,
                "data_url": f"data:{content_type};base64,{base64_string}",
                "filename": filename
            }
        except Exception as e:
            raise Exception(f"Failed to convert image: {str(e)}")

