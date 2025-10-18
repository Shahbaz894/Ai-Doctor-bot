# Import necessary modules
from dotenv import load_dotenv
import os
import base64
from groq import Groq
import logging

# Load environment variables
load_dotenv()

# Step 1: Setup GROQ API key
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

# Step 2: Setup logging
from logging_config import setup_logging  # Assuming you have this function in logging_config.py

# Set up the logger
logger = logging.getLogger(__name__)
setup_logging()

# Log that the environment has been loaded and the API key has been set
logger.info("Environment loaded and GROQ_API_KEY is set.")

# Step 3: Convert image to the required format
def encode_image(image_path):
    """Encodes the image into a base64 format required by the API."""
    logger.info(f"Encoding image from path: {image_path}")
    try:
        with open(image_path, "rb") as image_file:
            encoded_image = base64.b64encode(image_file.read()).decode('utf-8')
            logger.info("Image encoded successfully.")
            return encoded_image
    except Exception as e:
        logger.error(f"Error encoding image: {e}")
        raise

# Step 4: Setup Multimodal LLM 
query = "Is there something wrong with my face?"
model = "llama-3.2-90b-vision-preview"

def analyze_image_with_query(query, model, encoded_image):
    """Analyzes the image with the provided query using the Groq API."""
    logger.info(f"Starting analysis with query: {query} and model: {model}")
    
    try:
        # Setup the client and messages for the request
        client = Groq()
        messages = [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": query},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{encoded_image}"}}
                ]
            }
        ]
        
        # Send the request to the API
        chat_completion = client.chat.completions.create(messages=messages, model=model)
        logger.info("Request to Groq API was successful.")
        
        # Return the response content
        result = chat_completion.choices[0].message.content
        logger.info(f"Received response: {result}")
        return result

    except Exception as e:
        logger.error(f"Error during analysis: {e}")
        raise
