"""
AI Tools API Router
Endpoints for AI-powered content generation using Gemini
"""

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field
from typing import Optional
import sys
from pathlib import Path

# Add app to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from app.services.teacher_copilot import teacher_copilot
import logging

logger = logging.getLogger(__name__)

router = APIRouter()


# ==================== Request Models ====================

class AssignmentRequest(BaseModel):
    subject: str = Field(..., description="Subject name (e.g., Mathematics, Science)")
    grade: str = Field(..., description="Grade level (e.g., Grade 5, High School)")
    topic: str = Field(..., description="Topic to cover")
    difficulty: str = Field(default="medium", description="Difficulty level: easy, medium, hard")
    duration: int = Field(default=30, description="Estimated completion time in minutes")
    requirements: Optional[str] = Field(None, description="Additional requirements or instructions")


class ExamRequest(BaseModel):
    subject: str = Field(..., description="Subject name")
    grade: str = Field(..., description="Grade level")
    topics: str = Field(..., description="Topics to cover (comma-separated)")
    exam_type: str = Field(default="quiz", description="Type: quiz, midterm, final")
    duration: int = Field(default=60, description="Exam duration in minutes")
    total_marks: int = Field(default=50, description="Total marks")
    question_types: Optional[str] = Field(None, description="Question types (e.g., MCQ, Short Answer)")


class LessonPlanRequest(BaseModel):
    subject: str = Field(..., description="Subject name")
    grade: str = Field(..., description="Grade level")
    topic: str = Field(..., description="Topic to teach")
    duration: int = Field(default=45, description="Lesson duration in minutes")
    objectives: Optional[str] = Field(None, description="Learning objectives (comma-separated)")


# ==================== Response Models ====================

class AIResponse(BaseModel):
    success: bool
    content: str
    message: Optional[str] = None


# ==================== Endpoints ====================

@router.post("/generate-assignment", response_model=AIResponse)
async def generate_assignment(request: AssignmentRequest):
    """
    Generate an AI-powered assignment
    
    Creates a structured assignment with clear instructions, tasks,
    and evaluation criteria based on the provided parameters.
    """
    try:
        # Check if AI service is available
        if not teacher_copilot.is_available():
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="AI service is not available. Please configure GEMINI_API_KEY."
            )
        
        # Build professional prompt
        prompt = f"""
You are a senior academic curriculum designer and certified educator with extensive classroom experience.

Your task is to generate a highly professional, structured, classroom-ready assignment for a teacher.

PROFESSIONAL CONTENT RULES:
1. Use formal academic language.
2. Avoid casual tone or conversational phrasing.
3. Do NOT include emojis.
4. Do NOT include AI-style filler phrases (e.g., "Certainly!", "Great question!", "Of course!").
5. Maintain clarity, structure, and logical flow.
6. Ensure the document is print-ready.
7. Follow realistic school standards.
8. Align questions with Bloom's Taxonomy (knowledge to understanding to application to analysis to evaluation).
9. Ensure difficulty progression is appropriate for the grade level.
10. Avoid repetition and avoid generic or vague instructions.
11. Clearly mention marks for each question.

FORMATTING RULES:
1. Do NOT use bullet symbols of any kind. Do NOT use *, -, •, or any other bullet character anywhere in the output.
2. All section titles must be written in CAPITAL LETTERS and bold, for example: **LEARNING OBJECTIVES**
3. Use numbered lists (1, 2, 3...) wherever a list is needed.
4. Keep consistent numbering throughout.
5. Leave a blank line between each section.
6. Ensure professional layout suitable for institutional use.

ASSIGNMENT DETAILS:
Subject: {request.subject}
Grade Level: {request.grade}
Topic: {request.topic}
Difficulty: {request.difficulty}
Estimated Time: {request.duration} minutes
{f"Additional Requirements: {request.requirements}" if request.requirements else ""}

Generate the assignment using this exact structure:

**ASSIGNMENT TITLE**

Subject: {request.subject}
Grade Level: {request.grade}
Topic: {request.topic}
Total Marks: [calculate based on questions]

**LEARNING OBJECTIVES**
(Provide 3 to 5 measurable objectives using action verbs aligned to Bloom's Taxonomy. Number each objective.)

**INSTRUCTIONS TO STUDENTS**
(Clear submission expectations, formatting requirements, and academic integrity notice. Use numbered points only.)

**SECTION A: SHORT ANSWER QUESTIONS**
(Minimum 3 questions. Number each question. State marks clearly after each question number.)

**SECTION B: LONG ANSWER QUESTIONS**
(Minimum 2 questions. Number each question. State marks clearly after each question number.)

**SECTION C: APPLICATION AND CRITICAL THINKING QUESTIONS**
(Minimum {3 if request.difficulty == 'easy' else 2} higher-order thinking questions aligned to analysis or evaluation level. Number each question. State marks clearly.)

**OPTIONAL EXTENSION TASK**
(One enrichment activity for advanced learners. Written in paragraph or numbered form — no bullet symbols.)

**EVALUATION RUBRIC**
(Structured grading table or numbered criteria with marks distribution. Cover content accuracy, structure, analysis, and language.)

The final output must feel like it was prepared by a senior academic professional for institutional use. Do not include any introductory or closing remarks.
        """
        
        # Generate content
        logger.info(f"Generating assignment: {request.subject} - {request.topic}")
        content = await teacher_copilot.generate_with_gemini(prompt, temperature=0.7)
        
        return AIResponse(
            success=True,
            content=content,
            message="Assignment generated successfully"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to generate assignment: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate assignment: {str(e)}"
        )


@router.post("/generate-exam", response_model=AIResponse)
async def generate_exam(request: ExamRequest):
    """
    Generate an AI-powered exam/question paper
    
    Creates a structured exam with various question types,
    proper mark allocation, and clear instructions.
    """
    try:
        # Check if AI service is available
        if not teacher_copilot.is_available():
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="AI service is not available. Please configure GEMINI_API_KEY."
            )
        
        # Parse topics
        topics_list = [t.strip() for t in request.topics.split(',')]
        topics_formatted = '\n'.join([f"  - {topic}" for topic in topics_list])
        
        # Build professional prompt
        prompt = f"""
You are a senior academic curriculum designer and certified educator with extensive classroom experience.

Your task is to generate a highly professional, structured, print-ready examination paper for a teacher.

PROFESSIONAL CONTENT RULES:
1. Use formal academic language.
2. Avoid casual tone or conversational phrasing.
3. Do NOT include emojis.
4. Do NOT include AI-style filler phrases.
5. Maintain clarity, structure, and logical flow.
6. Ensure the document is print-ready.
7. Follow realistic school standards.
8. Align questions with Bloom's Taxonomy (knowledge to understanding to application to analysis to evaluation).
9. Ensure difficulty progression is appropriate for the grade level.
10. Avoid repetition.
11. Clearly indicate marks for every question.

FORMATTING RULES:
1. Do NOT use bullet symbols of any kind. Do NOT use *, -, •, or any other bullet character anywhere in the output.
2. All section titles must be written in CAPITAL LETTERS and bold, for example: **GENERAL INSTRUCTIONS**
3. Use numbered lists (1, 2, 3...) wherever a list is needed.
4. Keep consistent numbering throughout.
5. Leave a blank line between each section.
6. Ensure professional layout suitable for institutional use.

EXAMINATION DETAILS:
Subject: {request.subject}
Grade Level: {request.grade}
Examination Type: {request.exam_type.title()}
Duration: {request.duration} minutes
Total Marks: {request.total_marks}
Topics to Cover: {topics_formatted}
{f"Preferred Question Types: {request.question_types}" if request.question_types else ""}

Generate the examination paper using this exact structure:

**EXAMINATION TITLE**

Subject: {request.subject}
Grade: {request.grade}
Time Duration: {request.duration} Minutes
Total Marks: {request.total_marks}

**GENERAL INSTRUCTIONS**
(Formal instructions covering time management, attempt rules, permitted materials, writing guidelines, and academic conduct. Use numbered points only. No bullet symbols.)

**SECTION A: OBJECTIVE TYPE**
(Multiple choice or true/false questions, 1 mark each. Provide 4 options labeled A, B, C, D for MCQs. Number each question. Cover all listed topics.)

**SECTION B: SHORT ANSWER**
(Short answer questions, 3 to 5 marks each. Require precise factual and conceptual responses. State marks after each question number.)

**SECTION C: LONG ANSWER**
(Long answer questions, 8 to 15 marks each. Require detailed explanations and analysis. Include numbered sub-parts where appropriate. State marks after each question number.)

**SECTION D: CASE STUDY AND ANALYTICAL**
(One or two scenario-based or analytical questions. Require application of knowledge to a given situation, 10 to 15 marks each. State marks after each question number.)

Ensure the total marks across all sections add up exactly to {request.total_marks}.
The final output must feel like it was prepared by a senior academic professional for institutional examination use. Do not include any introductory or closing remarks.
        """
        
        # Generate content
        logger.info(f"Generating exam: {request.subject} - {request.exam_type}")
        content = await teacher_copilot.generate_with_gemini(prompt, temperature=0.6)
        
        return AIResponse(
            success=True,
            content=content,
            message="Exam generated successfully"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to generate exam: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate exam: {str(e)}"
        )


@router.post("/generate-lesson-plan", response_model=AIResponse)
async def generate_lesson_plan(request: LessonPlanRequest):
    """
    Generate an AI-powered lesson plan
    
    Creates a detailed, structured lesson plan with objectives,
    activities, and assessment methods.
    """
    try:
        # Check if AI service is available
        if not teacher_copilot.is_available():
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="AI service is not available. Please configure GEMINI_API_KEY."
            )
        
        # Parse objectives if provided
        objectives_section = ""
        if request.objectives:
            objectives_list = [obj.strip() for obj in request.objectives.split(',')]
            objectives_formatted = '\n'.join([f"  - {obj}" for obj in objectives_list])
            objectives_section = f"- Learning Objectives:\n{objectives_formatted}"
        
        # Build professional prompt
        prompt = f"""
You are a senior academic curriculum designer and certified educator with extensive classroom experience.

Your task is to generate a highly professional, structured, classroom-ready lesson plan for a teacher.

PROFESSIONAL CONTENT RULES:
1. Use formal academic language.
2. Avoid casual tone or conversational phrasing.
3. Do NOT include emojis.
4. Do NOT include AI-style filler phrases.
5. Maintain clarity, structure, and logical flow.
6. Ensure the document is print-ready.
7. Follow realistic school standards.
8. Learning objectives must be measurable and aligned to Bloom's Taxonomy.
9. Avoid repetition and avoid generic or vague instructions.

FORMATTING RULES:
1. Do NOT use bullet symbols of any kind. Do NOT use *, -, •, or any other bullet character anywhere in the output.
2. All section titles must be written in CAPITAL LETTERS and bold, for example: **LEARNING OBJECTIVES**
3. Use numbered lists (1, 2, 3...) wherever a list is needed.
4. Keep consistent numbering throughout.
5. Leave a blank line between each section.
6. Ensure professional layout suitable for institutional use.

LESSON DETAILS:
Subject: {request.subject}
Grade Level: {request.grade}
Topic: {request.topic}
Duration: {request.duration} minutes
{objectives_section}

Generate the lesson plan using this exact structure:

**LESSON TITLE**

Grade: {request.grade}
Subject: {request.subject}
Duration: {request.duration} Minutes
Topic: {request.topic}

**LEARNING OBJECTIVES**
(Provide 3 to 5 measurable objectives using Bloom's Taxonomy action verbs such as identify, explain, apply, analyse, evaluate, or create. Number each objective.)

**MATERIALS REQUIRED**
(List all physical and digital resources, tools, textbooks, and equipment needed. Use numbered format only.)

**INTRODUCTION AND WARM-UP**
(5 to 10 minutes. Describe an activity to activate prior knowledge and introduce the topic. Written in paragraph or numbered format. No bullet symbols.)

**TEACHING METHODOLOGY**

**DIRECT INSTRUCTION**
(15 to 20 minutes. Describe core content delivery including key concepts, definitions, examples, and structured explanations. Include pedagogical strategies such as think-aloud, modelling, or visual aids. Use numbered steps.)

**GUIDED PRACTICE**
(10 to 15 minutes. Describe structured activities where students practise with teacher support. Include scaffolding strategies and collaborative learning where applicable. Use numbered steps.)

**COLLABORATIVE ACTIVITY**
(Describe a group or pair-based task requiring application of the lesson content. Specify roles and expected outcomes. Use numbered steps.)

**ASSESSMENT STRATEGY**
(Describe formative checks during the lesson such as questioning, exit slips, or observation. Include summative options if applicable. Use numbered points only.)

**DIFFERENTIATION STRATEGY**
(Specify adaptations for struggling learners, advanced learners, and English language learners. Use numbered points for each category.)

**CLOSURE**
(5 minutes. Provide a structured summary, key takeaways, and preview of the next lesson. Written in paragraph or numbered format.)

**HOMEWORK AND EXTENSION ACTIVITY**
(One relevant and purposeful task to reinforce or extend the lesson content. Written in paragraph or numbered format. No bullet symbols.)

The final output must feel like it was prepared by a senior academic professional for institutional use. Do not include any introductory or closing remarks.
        """
        
        # Generate content
        logger.info(f"Generating lesson plan: {request.subject} - {request.topic}")
        content = await teacher_copilot.generate_with_gemini(prompt, temperature=0.7)
        
        return AIResponse(
            success=True,
            content=content,
            message="Lesson plan generated successfully"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to generate lesson plan: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate lesson plan: {str(e)}"
        )


# Health check endpoint
@router.get("/health")
async def ai_tools_health():
    """Check if AI tools are available"""
    is_available = teacher_copilot.is_available()
    return {
        "status": "healthy" if is_available else "unavailable",
        "ai_service": "available" if is_available else "not configured",
        "model": "gemini-2.5-flash" if is_available else None
    }
