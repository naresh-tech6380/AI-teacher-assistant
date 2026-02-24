from google import genai
from google.genai import types
from typing import Dict, Any, List, Optional
import json
from core.config import settings
from schemas.assignment import AssignmentGenerate
from schemas.question_paper import QuestionPaperGenerate

class GeminiService:
    """Central AI Service Layer - Reusable Gemini wrapper for entire app"""
    
    def __init__(self):
        """Initialize Gemini client with API key from settings"""
        self.client = genai.Client(api_key=settings.GEMINI_API_KEY)
        self.model_id = f"models/{settings.GEMINI_MODEL}"
    
    # ==================== Core Methods ====================
    
    async def generate_content(self, prompt: str, temperature: float = 0.7) -> str:
        """
        Core method: Generate content using Gemini API
        
        Args:
            prompt: The prompt to send to Gemini
            temperature: Controls randomness (0.0-1.0). Higher = more creative
            
        Returns:
            Generated text content
        """
        try:
            response = self.client.models.generate_content(
                model=self.model_id,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=temperature,
                )
            )
            return response.text
        except Exception as e:
            raise Exception(f"Gemini API error: {str(e)}")
    
    async def chat_response(self, message: str, context: Optional[str] = None) -> str:
        """
        Generate a chat response with optional context
        
        Args:
            message: User's message
            context: Optional context/history for the conversation
            
        Returns:
            AI's response
        """
        prompt = f"{context}\n\nUser: {message}\nAssistant:" if context else f"User: {message}\nAssistant:"
        return await self.generate_content(prompt, temperature=0.8)
    
    async def generate_structured_content(
        self, 
        prompt: str, 
        expected_format: str = "json"
    ) -> Dict[str, Any]:
        """
        Generate structured content (JSON) from Gemini
        
        Args:
            prompt: The prompt requesting structured data
            expected_format: Expected format (currently only 'json' supported)
            
        Returns:
            Parsed JSON as dictionary
        """
        try:
            content = await self.generate_content(prompt, temperature=0.6)
            
            # Clean up markdown code blocks if present
            content = content.strip()
            if content.startswith("```json"):
                content = content[7:]
            if content.startswith("```"):
                content = content[3:]
            if content.endswith("```"):
                content = content[:-3]
            content = content.strip()
            
            # Parse and return JSON
            return json.loads(content)
        
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse Gemini response as JSON: {str(e)}")
        except Exception as e:
            raise Exception(f"Gemini API error: {str(e)}")
    
    # ==================== Helper Functions ====================
    
    async def generate_assignment_from_prompt(
        self, 
        subject: str,
        topic: str,
        difficulty: str = "medium",
        assignment_type: str = "homework",
        duration_minutes: int = 60,
        additional_requirements: Optional[str] = None
    ) -> str:
        """
        Helper: Generate assignment from simple parameters
        
        Args:
            subject: Subject name
            topic: Topic to cover
            difficulty: easy, medium, or hard
            assignment_type: homework, project, quiz, or essay
            duration_minutes: Estimated completion time
            additional_requirements: Any additional requirements
            
        Returns:
            Generated assignment text
        """
        prompt = f"""
Create a {difficulty} level {assignment_type} assignment for {subject} on the topic "{topic}".

Requirements:
- Estimated completion time: {duration_minutes} minutes
- Difficulty level: {difficulty}
- Assignment type: {assignment_type}
{f"- Additional requirements: {additional_requirements}" if additional_requirements else ""}

Please provide:
1. Clear assignment title
2. Detailed instructions for students
3. Specific tasks or questions (numbered)
4. Evaluation criteria with point breakdown
5. Any necessary resources or references

Format the response in a clear, structured manner suitable for students. Use markdown formatting.
        """
        return await self.generate_content(prompt)
    
    async def generate_question_paper_from_prompt(
        self,
        subject: str,
        topics: List[str],
        exam_type: str = "midterm",
        duration_minutes: int = 90,
        total_marks: int = 50,
        question_types: Optional[Dict[str, int]] = None
    ) -> Dict[str, Any]:
        """
        Helper: Generate question paper from simple parameters
        
        Args:
            subject: Subject name
            topics: List of topics to cover
            exam_type: midterm, final, quiz, etc.
            duration_minutes: Exam duration
            total_marks: Total marks for the exam
            question_types: Dict of question types and counts
            
        Returns:
            Structured question paper data
        """
        if question_types is None:
            question_types = {"mcq": 5, "short_answer": 3, "long_answer": 2}
        
        topics_str = ', '.join(topics)
        distribution_str = ', '.join([f"{count} {qtype}" for qtype, count in question_types.items()])
        
        prompt = f"""
Create a {exam_type} question paper for "{subject}".

Specifications:
- Duration: {duration_minutes} minutes
- Total marks: {total_marks}
- Topics to cover: {topics_str}
- Question distribution: {distribution_str}

IMPORTANT: Return ONLY a valid JSON object with this exact structure:
{{
    "title": "Question Paper Title",
    "instructions": "General instructions for students",
    "questions": [
        {{
            "number": 1,
            "text": "Question text here",
            "marks": 10,
            "type": "mcq"
        }}
    ]
}}

Make sure the total marks add up to {total_marks}.
Return ONLY the JSON, nothing else.
        """
        
        return await self.generate_structured_content(prompt)
    
    async def generate_lesson_plan(
        self,
        subject: str,
        topic: str,
        grade_level: str,
        duration_minutes: int = 45,
        learning_objectives: Optional[List[str]] = None
    ) -> str:
        """
        Helper: Generate a lesson plan
        
        Args:
            subject: Subject name
            topic: Topic to teach
            grade_level: Grade or level of students
            duration_minutes: Lesson duration
            learning_objectives: List of learning objectives
            
        Returns:
            Generated lesson plan
        """
        objectives_str = "\n".join([f"- {obj}" for obj in learning_objectives]) if learning_objectives else "Define appropriate learning objectives"
        
        prompt = f"""
Create a comprehensive lesson plan for teaching {topic} in {subject} to {grade_level} students.

Lesson Details:
- Duration: {duration_minutes} minutes
- Topic: {topic}
- Subject: {subject}
- Grade Level: {grade_level}

Learning Objectives:
{objectives_str}

Please provide:
1. Lesson title and overview
2. Learning objectives (if not provided above)
3. Materials needed
4. Introduction/Hook (5-10 minutes)
5. Main instruction activities (step-by-step)
6. Practice activities
7. Assessment methods
8. Closure/Summary
9. Homework/Extension activities
10. Differentiation strategies

Format as a detailed, ready-to-use lesson plan.
        """
        
        return await self.generate_content(prompt, temperature=0.7)
    
    async def generate_answer_key(
        self,
        questions: List[Dict[str, Any]],
        subject: str,
        include_explanations: bool = True
    ) -> str:
        """
        Helper: Generate answer key for questions
        
        Args:
            questions: List of question dictionaries
            subject: Subject name
            include_explanations: Whether to include detailed explanations
            
        Returns:
            Generated answer key
        """
        questions_str = "\n".join([
            f"{q.get('number', i+1)}. {q.get('text', '')} ({q.get('marks', 0)} marks)"
            for i, q in enumerate(questions)
        ])
        
        prompt = f"""
Create a comprehensive answer key for the following {subject} questions.

Questions:
{questions_str}

Please provide:
1. Correct answers for each question
2. {"Detailed explanations for each answer" if include_explanations else "Brief answer descriptions"}
3. Marking scheme/rubric for each question
4. Common mistakes students might make
5. Key points that must be included for full marks

Format the answer key clearly with question numbers matching the original questions.
        """
        
        return await self.generate_content(prompt, temperature=0.5)
    
    async def generate_feedback(
        self,
        student_answer: str,
        correct_answer: str,
        question: str,
        max_marks: int
    ) -> Dict[str, Any]:
        """
        Helper: Generate personalized feedback for student answers
        
        Args:
            student_answer: Student's submitted answer
            correct_answer: The correct/model answer
            question: The original question
            max_marks: Maximum marks for this question
            
        Returns:
            Structured feedback with marks and suggestions
        """
        prompt = f"""
Evaluate the following student answer and provide constructive feedback.

Question: {question}
Maximum Marks: {max_marks}

Correct Answer:
{correct_answer}

Student's Answer:
{student_answer}

Provide a JSON response with:
{{
    "marks_awarded": <number between 0 and {max_marks}>,
    "percentage": <percentage score>,
    "strengths": ["list of what student did well"],
    "areas_for_improvement": ["list of areas to improve"],
    "detailed_feedback": "Comprehensive feedback paragraph",
    "suggestions": ["specific suggestions for improvement"]
}}

Be constructive, encouraging, and specific in your feedback.
Return ONLY the JSON, nothing else.
        """
        
        return await self.generate_structured_content(prompt)
    
    # ==================== Schema-based Methods (Existing) ====================
    
    async def generate_assignment(self, request: AssignmentGenerate) -> str:
        """Generate assignment content using schema-based request"""
        return await self.generate_assignment_from_prompt(
            subject=request.subject,
            topic=request.topic,
            difficulty=request.difficulty_level.value,
            assignment_type=request.assignment_type.value,
            duration_minutes=request.estimated_time_minutes,
            additional_requirements=request.additional_requirements
        )
    
    async def generate_question_paper(self, request: QuestionPaperGenerate) -> Dict[str, Any]:
        """Generate question paper using schema-based request"""
        result = await self.generate_question_paper_from_prompt(
            subject=request.subject,
            topics=request.topics_covered,
            exam_type=request.exam_type.value,
            duration_minutes=request.duration_minutes,
            total_marks=request.total_marks,
            question_types=request.question_distribution
        )
        
        return {
            "content": result.get("title", f"{request.subject} - {request.exam_type.value.title()} Exam"),
            "questions": result.get("questions", []),
            "instructions": result.get("instructions", "Read all questions carefully before answering."),
            "topics_covered": request.topics_covered
        }

# Global Gemini service instance
gemini_service = GeminiService()