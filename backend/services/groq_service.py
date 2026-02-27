"""
Service for Groq Vision API operations
"""
import json
from groq import Groq
from config import GROQ_MODEL, GRID_EXTRACTION_PROMPT


class GroqService:
    """Service for Groq Vision API operations"""

    def __init__(self, api_key: str):
        """
        Initialize Groq service with API key

        Args:
            api_key: Groq API key
        """
        self.client = Groq(api_key=api_key)
        self.model = GROQ_MODEL

    def extract_grid_from_image(self, base64_string: str, content_type: str) -> dict:
        """
        Extract alphabet grid from base64 image using Groq Vision

        Args:
            base64_string: Base64 encoded image data
            content_type: MIME type of the image

        Returns:
            Dictionary with grid data and raw response

        Raises:
            Exception: If API call fails or response parsing fails
        """
        try:
            # Clean the base64 data
            base64_data = base64_string.strip()
            if base64_data.startswith('data:'):
                base64_data = base64_data.split(',', 1)[1]

            # Construct the image URL for Groq API
            image_url = f"data:{content_type};base64,{base64_data}"

            # Create the messages payload
            messages = [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": GRID_EXTRACTION_PROMPT
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": image_url
                            }
                        }
                    ]
                }
            ]

            # Call Groq API
            chat_completion = self.client.chat.completions.create(
                messages=messages,
                model=self.model
            )

            # Extract and parse response
            response_text = chat_completion.choices[0].message.content
            grid_data = self._parse_grid_response(response_text)

            return {
                "grid": grid_data,
                "raw_response": response_text
            }
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse grid JSON from Groq response: {str(e)}")
        except Exception as e:
            raise Exception(f"Error processing image with Groq: {str(e)}")

    @staticmethod
    def _parse_grid_response(response_text: str) -> list:
        """
        Parse grid data from Groq response

        Args:
            response_text: Raw response text from Groq

        Returns:
            Parsed 2D array of grid data

        Raises:
            json.JSONDecodeError: If JSON parsing fails
        """
        # Clean the response - remove markdown code blocks if present
        cleaned_response = response_text.strip()
        if cleaned_response.startswith('```'):
            cleaned_response = cleaned_response.split('```')[1]
            if cleaned_response.startswith('json'):
                cleaned_response = cleaned_response[4:]
            cleaned_response = cleaned_response.strip()

        # Parse JSON
        return json.loads(cleaned_response)

