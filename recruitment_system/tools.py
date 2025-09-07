import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Dict, List

from crewai.tools import BaseTool
import PyPDF2
import speech_recognition as sr
import pyttsx3
from config import Config

class ResumeParserTool(BaseTool):
    name: str = "Resume Parser"
    description: str = "Extracts text content from PDF resume files"
    
    def _run(self, resume_path: str) -> str:
        try:
            with open(resume_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text()
                return text
        except Exception as e:
            return f"Error reading resume: {str(e)}"

class EmailSenderTool(BaseTool):
    name: str = "Email Sender"
    description: str = "Sends email notifications to candidates"
    
    def _run(self, recipient_email: str, subject: str, body: str) -> str:
        try:
            msg = MIMEMultipart()
            msg['From'] = Config.EMAIL_USER
            msg['To'] = recipient_email
            msg['Subject'] = subject
            
            msg.attach(MIMEText(body, 'plain'))
            
            server = smtplib.SMTP(Config.EMAIL_HOST, Config.EMAIL_PORT)
            server.starttls()
            server.login(Config.EMAIL_USER, Config.EMAIL_PASSWORD)
            server.sendmail(Config.EMAIL_USER, recipient_email, msg.as_string())
            server.quit()
            
            return f"Email sent successfully to {recipient_email}"
        except Exception as e:
            return f"Failed to send email: {str(e)}"

class QuestionGeneratorTool(BaseTool):
    name: str = "Question Generator"
    description: str = "Generates technical multiple choice questions based on skills"
    
    def _run(self, skills: List[str], num_questions: int = 10) -> List[Dict]:
        # This would integrate with your preferred question generation service
        # For now, returning a template structure
        questions = []
        for i, skill in enumerate(skills[:num_questions]):
            question = {
                "id": i + 1,
                "skill": skill,
                "question": f"What is a key concept in {skill}?",
                "options": ["Option A", "Option B", "Option C", "Option D"],
                "correct_answer": "A",
                "difficulty": "medium"
            }
            questions.append(question)
        return questions

# Simple audio utilities - not CrewAI tools
class AudioUtils:
    @staticmethod
    def speak(text: str) -> None:
        """Convert text to speech"""
        try:
            engine = pyttsx3.init()
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print(f"Text-to-speech error: {e}")
    
    @staticmethod
    def listen() -> str:
        """Convert speech to text"""
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print("🎤 Listening... (speak now)")
            try:
                audio = recognizer.listen(source, timeout=10, phrase_time_limit=30)
                text = recognizer.recognize_google(audio)
                print(f"You said: {text}")
                return text
            except sr.UnknownValueError:
                return "Sorry, I couldn't understand what you said."
            except sr.RequestError as e:
                return f"Speech recognition error: {e}"
            except Exception as e:
                return f"Audio error: {e}"
