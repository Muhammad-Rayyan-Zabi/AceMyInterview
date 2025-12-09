import os
import io
import base64
import speech_recognition as sr
from gtts import gTTS
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_google_genai.chat_models import ChatGoogleGenerativeAIError
from langchain_core.prompts import PromptTemplate

from config import GOOGLE_API_KEY
os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY

# Check if PyAudio is available
def is_audio_available():
    try:
        import pyaudio
        # Try to initialize PyAudio to verify it works
        p = pyaudio.PyAudio()
        device_count = p.get_device_count()
        p.terminate()
        return device_count > 0
    except (ImportError, AttributeError, OSError):
        return False

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
)

def generate_interview_questions(job_role, job_description, interview_type):
    import time
    import re
    
    prompt_template = """
You are an expert interviewer. Based on the following job role, job description, and interview type, generate 5 tailored interview questions that assess a candidate's fit for the role.

Job Role: {job_role}
Job Description: {job_description}
Interview Type: {interview_type}

Provide the questions as a numbered list.
"""
    prompt = PromptTemplate(
        input_variables=["job_role", "job_description", "interview_type"],
        template=prompt_template
    )
    chain = prompt | llm
    
    max_retries = 2
    for attempt in range(max_retries):
        try:
            questions_output = chain.invoke({
                "job_role": job_role,
                "job_description": job_description,
                "interview_type": interview_type
            }).content
            questions = [line.strip() for line in questions_output.split("\n")
                         if line.strip() and line.strip()[0].isdigit()]
            return questions
        except ChatGoogleGenerativeAIError as e:
            error_msg = str(e)
            if "RESOURCE_EXHAUSTED" in error_msg or "429" in error_msg or "quota" in error_msg.lower():
                # Extract retry delay if available
                retry_delay = None
                if "retry in" in error_msg.lower() or "retrydelay" in error_msg.lower():
                    # Try to find retry delay in seconds
                    match = re.search(r'retry in ([\d.]+)s', error_msg.lower())
                    if not match:
                        match = re.search(r'(\d+\.?\d*)\s*seconds?', error_msg.lower())
                    if match:
                        retry_delay = int(float(match.group(1))) + 2  # Add 2 seconds buffer
                
                # If we have retries left and a retry delay, wait and retry
                if attempt < max_retries - 1 and retry_delay and retry_delay < 120:  # Only retry if delay is less than 2 minutes
                    time.sleep(retry_delay)
                    continue  # Retry the request
                
                # Otherwise, raise error with helpful message
                if retry_delay:
                    delay_minutes = retry_delay // 60
                    delay_seconds = retry_delay % 60
                    if delay_minutes > 0:
                        delay_str = f"{delay_minutes} minute{'s' if delay_minutes > 1 else ''} and {delay_seconds} second{'s' if delay_seconds != 1 else ''}"
                    else:
                        delay_str = f"{delay_seconds} second{'s' if delay_seconds != 1 else ''}"
                else:
                    delay_str = "a few minutes"
                
                raise RuntimeError(
                    f"⚠️ API Quota Exceeded: You've reached the daily limit for the free tier (20 requests/day).\n\n"
                    f"Please wait {delay_str} and try again, or try again tomorrow.\n"
                    f"You can also upgrade your Google AI Studio plan for higher limits.\n\n"
                    f"For more info: https://ai.google.dev/gemini-api/docs/rate-limits"
                )
            elif "API key" in error_msg.lower() or "invalid" in error_msg.lower() or "not valid" in error_msg.lower():
                raise RuntimeError("❌ Invalid API key. Please check your Google API key in config.py")
            else:
                raise RuntimeError(f"❌ Error generating questions: {error_msg[:200]}")
        except Exception as e:
            if attempt == max_retries - 1:  # Last attempt
                raise RuntimeError(f"❌ Unexpected error generating questions: {str(e)[:200]}")
            # Otherwise, retry
            time.sleep(2)
            continue
    
    # If we exhausted retries
    raise RuntimeError("❌ Failed to generate questions after multiple attempts. Please try again later.")

def record_audio():
    if not is_audio_available():
        raise RuntimeError("PyAudio is not installed. Please type your answer in the text box below instead.")
    try:
        import time
        import pyaudio
        import wave
        import io
        
        r = sr.Recognizer()
        r.energy_threshold = 3000
        r.dynamic_energy_threshold = True
        
        # Record for exactly 30 seconds using PyAudio directly
        CHUNK = 1024
        FORMAT = pyaudio.paInt16
        CHANNELS = 1
        RATE = 44100
        RECORD_SECONDS = 30  # Exactly 30 seconds
        
        p = pyaudio.PyAudio()
        
        # Open stream
        stream = p.open(format=FORMAT,
                       channels=CHANNELS,
                       rate=RATE,
                       input=True,
                       frames_per_buffer=CHUNK)
        
        frames = []
        
        # Record for exactly 30 seconds
        for i in range(0, int(RATE / CHUNK * RECORD_SECONDS)):
            data = stream.read(CHUNK)
            frames.append(data)
        
        # Stop and close stream
        stream.stop_stream()
        stream.close()
        p.terminate()
        
        # Convert frames to raw audio bytes
        audio_bytes = b''.join(frames)
        
        # Create AudioData object for speech recognition
        # AudioData requires: (frame_data, sample_rate, sample_width)
        sample_width = p.get_sample_size(FORMAT)
        audio_data = sr.AudioData(audio_bytes, RATE, sample_width)
        
        try:
            # Use Google Speech Recognition
            text = r.recognize_google(audio_data)
            return text
        except sr.UnknownValueError:
            raise RuntimeError("Could not understand audio. Please speak more clearly or type your answer.")
        except sr.RequestError as e:
            raise RuntimeError(f"Error with speech recognition service: {e}. Please check your internet connection.")
        except Exception as e:
            raise RuntimeError(f"Error recognizing speech: {e}")
            
    except OSError as e:
        if "No default input device" in str(e) or "Invalid number of channels" in str(e):
            raise RuntimeError("Microphone not found or not accessible. Please check your microphone settings and try again.")
        raise RuntimeError(f"Error accessing microphone: {e}. Please check your microphone permissions.")
    except AttributeError as e:
        if "PyAudio" in str(e):
            raise RuntimeError("PyAudio is not installed. Please type your answer in the text box below instead.")
        raise
    except Exception as e:
        if isinstance(e, RuntimeError):
            raise
        raise RuntimeError(f"Error recording audio: {e}. Please try typing your answer instead.")

def generate_feedback(transcript):
    feedback_prompt = """
You are an expert interviewer. Please review the following interview transcript and provide detailed feedback including:
- Strengths in the candidate's responses,
- Areas for improvement,
- Overall suggestions for interview improvement,
- An overall score out of 10.

Interview Transcript:
{transcript}

Provide your response in a clear, structured format.
"""
    prompt = PromptTemplate(
        input_variables=["transcript"],
        template=feedback_prompt
    )
    chain = prompt | llm
    try:
        feedback = chain.invoke({"transcript": transcript}).content
        return feedback
    except ChatGoogleGenerativeAIError as e:
        error_msg = str(e)
        if "RESOURCE_EXHAUSTED" in error_msg or "429" in error_msg or "quota" in error_msg.lower():
            # Extract retry delay if available
            retry_delay = None
            import re
            if "retry in" in error_msg.lower() or "retrydelay" in error_msg.lower():
                # Try to find retry delay in seconds
                match = re.search(r'retry in ([\d.]+)s', error_msg.lower())
                if not match:
                    match = re.search(r'(\d+\.?\d*)\s*seconds?', error_msg.lower())
                if match:
                    retry_delay = int(float(match.group(1)))
            
            if retry_delay:
                delay_minutes = retry_delay // 60
                delay_seconds = retry_delay % 60
                if delay_minutes > 0:
                    delay_str = f"{delay_minutes} minute{'s' if delay_minutes > 1 else ''} and {delay_seconds} second{'s' if delay_seconds != 1 else ''}"
                else:
                    delay_str = f"{delay_seconds} second{'s' if delay_seconds != 1 else ''}"
            else:
                delay_str = "a few minutes"
            
            raise RuntimeError(
                f"⚠️ API Quota Exceeded: You've reached the daily limit for the free tier (20 requests/day).\n\n"
                f"Please wait {delay_str} and try again, or try again tomorrow.\n"
                f"You can also upgrade your Google AI Studio plan for higher limits.\n\n"
                f"For more info: https://ai.google.dev/gemini-api/docs/rate-limits"
            )
        elif "API key" in error_msg.lower() or "invalid" in error_msg.lower() or "not valid" in error_msg.lower():
            raise RuntimeError("❌ Invalid API key. Please check your Google API key in config.py")
        else:
            raise RuntimeError(f"❌ Error generating feedback: {error_msg[:200]}")
    except Exception as e:
        raise RuntimeError(f"❌ Unexpected error generating feedback: {str(e)[:200]}")