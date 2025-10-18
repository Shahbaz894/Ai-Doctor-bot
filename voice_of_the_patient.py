# Importing necessary libraries
import logging
import os
import speech_recognition as sr
from pydub import AudioSegment
from io import BytesIO
from groq import Groq
from logging_config import setup_logging

# Setup logging configuration
setup_logging()

# Load environment variables (ensure .env is loaded if not using pipenv)
from dotenv import load_dotenv
load_dotenv()

# Record audio from the microphone and save as an MP3 file
def record_audio(file_path, timeout=20, phrase_time_limit=None):
    """
    Function to record audio from the microphone and save as an MP3 file.
    
    Args:
    file_path (str): Path to save the recorded audio file.
    timeout (int): Maximum time to wait for a phrase to start (in seconds).
    phrase_time_limit (int): Maximum time for the phrase to be recorded (in seconds).
    """
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            logging.info("Adjusting for ambient noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)  # Adjust for ambient noise
            logging.info("Start speaking now...")

            # Record the audio with the given time limits
            audio_data = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            logging.info("Recording complete.")
            
            # Convert the recorded audio to an MP3 file
            wav_data = audio_data.get_wav_data()
            audio_segment = AudioSegment.from_wav(BytesIO(wav_data))
            audio_segment.export(file_path, format="mp3", bitrate="128k")
            logging.info(f"Audio saved to {file_path}")

    except Exception as e:
        logging.error(f"An error occurred while recording audio: {e}")
        raise

# Function to transcribe audio using Groq API
def transcribe_with_groq(stt_model, audio_filepath, GROQ_API_KEY):
    """
    Transcribe the audio file using Groq's Speech-to-Text model.
    
    Args:
    stt_model (str): The STT model to be used.
    audio_filepath (str): Path to the audio file to be transcribed.
    GROQ_API_KEY (str): API key for Groq authentication.

    Returns:
    str: Transcribed text from the audio.
    """
    logger = logging.getLogger(__name__)

    # Check if the API key is available
    if not GROQ_API_KEY:
        logger.error("GROQ_API_KEY is missing in environment variables.")
        raise ValueError("Missing GROQ_API_KEY.")

    # Initialize Groq client
    client = Groq(api_key=GROQ_API_KEY)
    logger.info("Groq client initialized.")

    try:
        # Open and process the audio file
        with open(audio_filepath, "rb") as audio_file:
            logger.info(f"Transcribing audio from {audio_filepath} using {stt_model} model.")
            transcription = client.audio.transcriptions.create(
                model=stt_model,
                file=audio_file,
                language="en"
            )
            logger.info("Transcription complete.")
            return transcription.text

    except Exception as e:
        logger.error(f"Error during transcription: {e}")
        raise

# Record and transcribe audio
def main():
    # Define the path for the recorded audio
    audio_filepath = "patient_voice_test_for_patient.mp3"
    
    # Record the audio from the microphone and save it as an MP3 file
    record_audio(file_path=audio_filepath)

    # Load the API key from the environment variables
    GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
    stt_model = "whisper-large-v3"  # The model we want to use for transcription
    
    # Perform transcription on the recorded audio
    try:
        transcription_result = transcribe_with_groq(stt_model, audio_filepath, GROQ_API_KEY)
        logging.info(f"Transcription result: {transcription_result}")
    except Exception as e:
        logging.error(f"Failed to transcribe audio: {e}")

if __name__ == "__main__":
    main()
