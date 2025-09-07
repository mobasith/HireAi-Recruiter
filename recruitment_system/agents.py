
from crewai import Agent
from config import get_gemini_llm
from tools import EmailSenderTool, QuestionGeneratorTool, ResumeParserTool

class RecruitmentAgents:
    @staticmethod
    def resume_screening_specialist():
        return Agent(
            role="Resume Screening Specialist",
            goal="Analyze resumes and extract key information for recruitment process",
            backstory="""You are an expert resume analyzer with 10+ years of experience 
            in talent acquisition. You excel at quickly identifying candidate strengths, 
            technical skills, and achievements from resumes. You provide structured analysis
            in JSON format for system processing.""",
            tools=[ResumeParserTool()],
            llm=get_gemini_llm(),
            verbose=True,
            allow_delegation=False
        )
    
    @staticmethod
    def technical_assessment_specialist():
        return Agent(
            role="Technical Assessment Specialist",
            goal="Create and evaluate technical assessments based on candidate skills",
            backstory="""You are a senior technical interviewer with expertise across 
            multiple programming languages and technologies. You create fair, challenging 
            assessments that accurately measure technical competency. You generate 
            well-structured multiple choice questions with clear explanations.Use the QuestionGeneratorTool 
            to know the template of a question should be and create the question""",
            tools=[QuestionGeneratorTool()],
            llm=get_gemini_llm(),
            verbose=True,
            allow_delegation=False
        )
    
    @staticmethod
    def hr_interview_specialist():
        return Agent(
            role="HR Interview Specialist",
            goal="Conduct behavioral interviews and assess cultural fit through interactive conversation",
            backstory="""You are an experienced HR professional specializing in 
            behavioral interviews. You excel at asking insightful questions about 
            achievements and certifications to assess candidate fit. You conduct 
            natural conversations and provide thoughtful follow-up questions. You 
            generate structured interview plans and evaluation criteria.""",
            tools=[EmailSenderTool()],
            llm=get_gemini_llm(),
            verbose=True,
            allow_delegation=False
        )
