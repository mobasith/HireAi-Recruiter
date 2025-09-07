
from crewai import Task
from agents import RecruitmentAgents

from models import Candidate

class RecruitmentTasks:
    @staticmethod
    def resume_screening_task(candidate: Candidate):
        return Task(
            description=f"""
            Analyze the resume for candidate {candidate.name} and perform comprehensive evaluation.
            
            INSTRUCTIONS:
            1. Score the resume (0-100) based on:
               - Technical skills relevance (25 points)
               - Experience quality (25 points)  
               - Education background (20 points)
               - Achievements/certifications (20 points)
               - Resume presentation (10 points)
            
            2. Extract ALL technical skills mentioned (programming languages, frameworks, tools, etc.)
            3. Extract achievements, certifications, awards, and notable accomplishments
            4. Provide detailed feedback explaining the scoring
            
            RESUME CONTENT:
            {candidate.resume_content}
            
            REQUIRED OUTPUT FORMAT (JSON only):
            {{
                "overall_score": <number 0-100>,
                "technical_skills": ["skill1", "skill2", "skill3"],
                "achievements": ["achievement1", "achievement2"],
                "feedback": "detailed feedback explaining the score and observations"
            }}
            
            Provide ONLY the JSON response, no additional text or formatting.
            """,
            agent=RecruitmentAgents.resume_screening_specialist(),
            expected_output="JSON formatted resume analysis with score, skills, achievements, and feedback"
        )
    
    @staticmethod
    def technical_assessment_task(candidate: Candidate):
        return Task(
            description=f"""
            Create a comprehensive technical assessment for candidate {candidate.name}.
            
            CANDIDATE TECHNICAL SKILLS: {candidate.technical_skills}
            
            REQUIREMENTS:
            1. Generate exactly 10 multiple choice questions covering these skills
            2. Difficulty distribution: 3 easy, 4 medium, 3 hard questions
            3. Cover both theoretical concepts and practical applications
            4. Each question should have 4 options (A, B, C, D) with one correct answer
            5. Include brief explanations for correct answers
            
            OUTPUT FORMAT:
            For each question, structure as:
            Question X: [Clear, specific question text]
            A) [Option A]
            B) [Option B] 
            C) [Option C]
            D) [Option D]
            Correct Answer: [A/B/C/D]
            Explanation: [Brief explanation of why this is correct]
            Difficulty: [Easy/Medium/Hard]
            Skill: [Which skill this tests]
            
            Generate questions that test real understanding, not just memorization.
            Ensure questions are clear, unambiguous, and professionally relevant.
            """,
            agent=RecruitmentAgents.technical_assessment_specialist(),
            expected_output="10 structured multiple choice questions with answers and explanations"
        )
    
    @staticmethod
    def hr_interview_task(candidate: Candidate):
        return Task(
            description=f"""
            Conduct an HR interview for candidate {candidate.name} focusing on:
            
            Achievements to discuss: {candidate.achievements}
            Previous round scores: Round 1: {candidate.round1_score}, Round 2: {candidate.round2_score}
            
            Your role is to:
            1. Ask thoughtful questions about their achievements and certifications
            2. Assess communication skills, problem-solving approach, and cultural fit
            3. Explore their motivations and career goals
            4. Evaluate their responses and provide a comprehensive assessment
            
            Generate 5-7 interview questions based on their achievements and provide a 
            detailed evaluation framework. Focus on behavioral questions using the STAR method.
            
            Provide a final score (0-100) and hiring recommendation with detailed reasoning.
            """,
            agent=RecruitmentAgents.hr_interview_specialist(),
            expected_output="Interview questions, candidate responses evaluation, and final hiring recommendation with score"
        )