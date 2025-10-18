# If you don't use pipenv uncomment the following:
from dotenv import load_dotenv
load_dotenv()

# Step 1a: Setup Text to Speech–TTS–model with gTTS
import os
from gtts import gTTS
import logging

# Import logging configuration from your logging_config.py
from logging_config import setup_logging

# Setup logging configuration from the logging_config.py
setup_logging()

def text_to_speech_with_gtts_old(input_text, output_filepath):
    """
    Function to convert text to speech using the gTTS (Google Text-to-Speech) API.
    
    Args:
    input_text (str): The text to convert to speech.
    output_filepath (str): Path to save the converted audio file.
    """
    language = "en"
    
    try:
        logging.info("Converting text to speech using gTTS...")
        audioobj = gTTS(
            text=input_text,
            lang=language,
            slow=False
        )
        audioobj.save(output_filepath)
        logging.info(f"Audio saved to {output_filepath}")
    
    except Exception as e:
        logging.error(f"Error in gTTS conversion: {e}")

input_text = "Hi, this is Ai with Hassan!"
text_to_speech_with_gtts_old(input_text=input_text, output_filepath="gtts_testing.mp3")


# Step 1b: Setup Text to Speech–TTS–model with ElevenLabs
import elevenlabs
from elevenlabs.client import ElevenLabs

ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY")

def text_to_speech_with_elevenlabs_old(input_text, output_filepath):
    """
    Function to convert text to speech using ElevenLabs API.

    Args:
    input_text (str): The text to convert to speech.
    output_filepath (str): Path to save the converted audio file.
    """
    try:
        logging.info("Converting text to speech using ElevenLabs...")
        client = ElevenLabs(api_key=ELEVENLABS_API_KEY)
        audio = client.generate(
            text=input_text,
            voice="Aria",
            output_format="mp3_22050_32",
            model="eleven_turbo_v2"
        )
        elevenlabs.save(audio, output_filepath)
        logging.info(f"Audio saved to {output_filepath}")
    
    except Exception as e:
        logging.error(f"Error in ElevenLabs conversion: {e}")

# Uncomment to test ElevenLabs TTS
# text_to_speech_with_elevenlabs_old(input_text=input_text, output_filepath="elevenlabs_testing.mp3") 


# Step 2: Use Model for Text output to Voice (with autoplay)

import subprocess
import platform

def text_to_speech_with_gtts(input_text, output_filepath):
    """
    Convert text to speech using gTTS and play it based on the operating system.
    
    Args:
    input_text (str): The text to convert to speech.
    output_filepath (str): Path to save the converted audio file.
    """
    language = "en"
    
    try:
        logging.info("Converting text to speech using gTTS...")
        audioobj = gTTS(
            text=input_text,
            lang=language,
            slow=False
        )
        audioobj.save(output_filepath)
        logging.info(f"Audio saved to {output_filepath}")
        
        # Detect the operating system and play audio
        os_name = platform.system()
        if os_name == "Darwin":  # macOS
            subprocess.run(['afplay', output_filepath])
        elif os_name == "Windows":  # Windows
            subprocess.run(['powershell', '-c', f'(New-Object Media.SoundPlayer "{output_filepath}").PlaySync();'])
        elif os_name == "Linux":  # Linux
            subprocess.run(['aplay', output_filepath])  # Alternative: use 'mpg123' or 'ffplay'
        else:
            raise OSError("Unsupported operating system")
        logging.info(f"Audio played on {os_name} system.")
    
    except Exception as e:
        logging.error(f"An error occurred while trying to play the audio: {e}")

input_text = "Hi, this is Ai with Hassan, autoplay testing!"
# Uncomment to test gTTS with autoplay
# text_to_speech_with_gtts(input_text=input_text, output_filepath="gtts_testing_autoplay.mp3")


def text_to_speech_with_elevenlabs(input_text, output_filepath):
    """
    Convert text to speech using ElevenLabs and play it based on the operating system.
    
    Args:
    input_text (str): The text to convert to speech.
    output_filepath (str): Path to save the converted audio file.
    """
    try:
        logging.info("Converting text to speech using ElevenLabs...")
        client = ElevenLabs(api_key=ELEVENLABS_API_KEY)
        audio = client.generate(
            text=input_text,
            voice="Aria",
            output_format="mp3_22050_32",
            model="eleven_turbo_v2"
        )
        elevenlabs.save(audio, output_filepath)
        logging.info(f"Audio saved to {output_filepath}")
        
        # Detect the operating system and play audio
        os_name = platform.system()
        if os_name == "Darwin":  # macOS
            subprocess.run(['afplay', output_filepath])
        elif os_name == "Windows":  # Windows
            subprocess.run(['powershell', '-c', f'(New-Object Media.SoundPlayer "{output_filepath}").PlaySync();'])
        elif os_name == "Linux":  # Linux
            subprocess.run(['aplay', output_filepath])  # Alternative: use 'mpg123' or 'ffplay'
        else:
            raise OSError("Unsupported operating system")
        logging.info(f"Audio played on {os_name} system.")
    
    except Exception as e:
        logging.error(f"An error occurred while trying to play the audio: {e}")

# Uncomment to test ElevenLabs TTS with autoplay
 
text_to_speech_with_elevenlabs(input_text=input_text, output_filepath="elevenlabs_testing_autoplay.mp3")
 