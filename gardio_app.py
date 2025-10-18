# If you don't use pipenv uncomment the following:
from dotenv import load_dotenv
load_dotenv()

# VoiceBot UI with Gradio
import os
import gradio as gr
import logging

from brain_of_the_doctor import encode_image, analyze_image_with_query
from voice_of_the_patient import record_audio, transcribe_with_groq
from voice_of_the_doctor import text_to_speech_with_gtts, text_to_speech_with_elevenlabs

# Logging Configuration (from logging_config.py)
from logging_config import setup_logging

# Setup logging configuration
setup_logging()

# System prompt for the AI doctor
system_prompt = """You have to act as a professional doctor, I know you are not, but this is for learning purposes. 
            What's in this image? Do you find anything wrong with it medically? 
            If you make a differential, suggest some remedies for them. Do not add any numbers or special characters in 
            your response. Your response should be in one long paragraph. Also, always answer as if you are answering a real person.
            Do not say 'In the image I see' but say 'With what I see, I think you have ....'
            Don't respond as an AI model in markdown, your answer should mimic that of an actual doctor, not an AI bot. 
            Keep your answer concise (max 2 sentences). No preamble, start your answer right away please."""

def process_inputs(audio_filepath, image_filepath):
    """
    Process the input audio and image, transcribe audio to text, analyze the image, 
    and convert the doctor's response to speech.
    
    Args:
    audio_filepath (str): Path to the input audio file.
    image_filepath (str): Path to the input image file.
    
    Returns:
    tuple: Transcription text, doctor's response, and generated audio file.
    """
    
    try:
        logging.info("Processing input audio file...")
        # Convert speech to text using Groq
        speech_to_text_output = transcribe_with_groq(GROQ_API_KEY=os.environ.get("GROQ_API_KEY"), 
                                                     audio_filepath=audio_filepath,
                                                     stt_model="whisper-large-v3")
        logging.info("Speech-to-text transcription completed.")

        # Handle the image input
        if image_filepath:
            logging.info("Processing image for medical analysis...")
            doctor_response = analyze_image_with_query(query=system_prompt + speech_to_text_output, 
                                                       encoded_image=encode_image(image_filepath), 
                                                       model="llama-3.2-11b-vision-preview")
            logging.info("Image analysis completed.")
        else:
            doctor_response = "No image provided for me to analyze"
            logging.warning("No image was provided for analysis.")

        # Generate speech from doctor's response using ElevenLabs
        logging.info("Converting doctor's response to speech...")
        voice_of_doctor = text_to_speech_with_elevenlabs(input_text=doctor_response, output_filepath="final.mp3") 
        logging.info("Speech synthesis completed.")
        
        return speech_to_text_output, doctor_response, voice_of_doctor
    
    except Exception as e:
        logging.error(f"Error occurred while processing inputs: {e}")
        return None, None, None

# Create the Gradio interface
iface = gr.Interface(
    fn=process_inputs,
    inputs=[
        gr.Audio(sources=["microphone"], type="filepath"),  # Audio input (microphone)
        gr.Image(type="filepath")  # Image input (file path)
    ],
    outputs=[
        gr.Textbox(label="Speech to Text"),  # Textbox to show the speech transcription
        gr.Textbox(label="Doctor's Response"),  # Textbox to show the doctor's response
        gr.Audio("final.mp3")  # Audio output (doctor's response in speech)
    ],
    title="AI Doctor with Vision and Voice"
)

# Launch the interface
if __name__ == "__main__":
    try:
        logging.info("Launching Gradio interface...")
        iface.launch(debug=True)
        logging.info("Gradio interface launched successfully.")
    except Exception as e:
        logging.error(f"Error occurred while launching Gradio interface: {e}")

# URL for the local Gradio interface (access at http://127.0.0.1:7860)
