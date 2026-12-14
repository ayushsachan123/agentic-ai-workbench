import os
from dotenv import load_dotenv
load_dotenv()
import speech_recognition as sr
import sounddevice as sd
import pyttsx3
import io
import wave
from openai import OpenAI

SAMPLE_RATE = 16000
DURATION = 5  # seconds to record

SYSTEM_PROMPT = """You are an expert voice assistant.
Answer the user's query based on the information provided.
Keep answers concise and conversational."""

engine = pyttsx3.init()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

message_history = [{"role": "system", "content": SYSTEM_PROMPT}]

def record_audio():
    print("Listening...")
    audio_data = sd.rec(int(DURATION * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype='int16')
    sd.wait()
    return audio_data

def audio_to_wav_bytes(audio_data):
    buffer = io.BytesIO()
    with wave.open(buffer, 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(audio_data.tobytes())
    buffer.seek(0)
    return buffer

def speak(text):
    engine.say(text)
    engine.runAndWait()

def main():
    r = sr.Recognizer()
    r.pause_threshold = 2

    while True:
        audio_data = record_audio()
        wav_bytes = audio_to_wav_bytes(audio_data)

        print("Recognizing...")
        try:
            with sr.AudioFile(wav_bytes) as source:
                audio = r.record(source)
                stt = r.recognize_google(audio)
        except sr.UnknownValueError:
            print("Could not understand audio, listening again...")
            continue
        except sr.RequestError as e:
            print(f"Speech recognition error: {e}")
            continue

        print(f"You said: {stt}")

        message_history.append({"role": "user", "content": stt})

        response = client.chat.completions.create(
            model="gemini-2.0-flash",
            messages=message_history
        )

        ai_text = response.choices[0].message.content
        message_history.append({"role": "assistant", "content": ai_text})

        print(f"Assistant: {ai_text}")
        speak(ai_text)

main()
