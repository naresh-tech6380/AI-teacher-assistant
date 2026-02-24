from typing import Dict, Any, List
from core.config import settings
from schemas.assignment import AssignmentGenerate
from schemas.question_paper import QuestionPaperGenerate

class AIService:
    def __init__(self):
        """Initialize AI service - uses Gemini if API key is available, otherwise uses mock"""
        self.api_key = settings.GEMINI_API_KEY
        self.model = settings.GEMINI_MODEL
        self.use_gemini = bool(self.api_key and self.api_key != "your-gemini-api-key-here")
        
        if self.use_gemini:
            # Import Gemini service only if we have a valid API key
            from services.gemini_service import gemini_service
            self.gemini_service = gemini_service
    
    async def generate_assignment(self, request: AssignmentGenerate) -> str:
        """Generate assignment content using AI"""
        
        if self.use_gemini:
            # Use real Gemini API
            return await self.gemini_service.generate_assignment(request)
        else:
            # Use mock implementation
            return self._generate_mock_assignment(request)
    
    async def generate_question_paper(self, request: QuestionPaperGenerate) -> Dict[str, Any]:
        """Generate question paper using AI"""
        
        if self.use_gemini:
            # Use real Gemini API
            return await self.gemini_service.generate_question_paper(request)
        else:
            # Use mock implementation
            return self._generate_mock_question_paper(request)
    
    def _generate_mock_assignment(self, request: AssignmentGenerate) -> str:
        """Mock assignment generation (fallback when no API key)"""
        mock_content = f"""
# {request.subject} Assignment: {request.topic}

## Assignment Type: {request.assignment_type.value.title()}
## Difficulty Level: {request.difficulty_level.value.title()}
## Estimated Time: {request.estimated_time_minutes} minutes

### Instructions:
Complete the following tasks related to {request.topic} in {request.subject}.

### Tasks:
1. Research and explain the key concepts of {request.topic}
2. Provide practical examples demonstrating your understanding
3. Analyze the importance of {request.topic} in {request.subject}
4. Create a summary of your findings

### Evaluation Criteria:
- Understanding of concepts (25%)
- Quality of examples (25%)
- Analysis depth (25%)
- Presentation and clarity (25%)

### Additional Requirements:
{request.additional_requirements or "Follow standard academic formatting guidelines."}

### Submission:
Submit your completed assignment by the due date specified by your instructor.

---
*Note: This is a mock assignment. Add your Gemini API key to .env to generate AI-powered content.*
        """
        return mock_content.strip()
    
    def _generate_mock_question_paper(self, request: QuestionPaperGenerate) -> Dict[str, Any]:
        """Mock question paper generation (fallback when no API key)"""
        mock_questions = [
            {
                "number": 1,
                "text": f"Define and explain the key concepts of {request.topics_covered[0] if request.topics_covered else request.subject}.",
                "marks": 10,
                "type": "short_answer"
            },
            {
                "number": 2,
                "text": f"Analyze the practical applications of {request.topics_covered[1] if len(request.topics_covered) > 1 else request.subject}.",
                "marks": 15,
                "type": "long_answer"
            },
            {
                "number": 3,
                "text": f"Compare and contrast different approaches in {request.subject}.",
                "marks": 20,
                "type": "long_answer"
            }
        ]
        
        return {
            "content": f"Question Paper for {request.subject} - {request.exam_type.value.title()}",
            "questions": mock_questions,
            "instructions": "Read all questions carefully. Answer all questions. Time allowed: {} minutes. [MOCK MODE - Add Gemini API key to enable AI generation]".format(request.duration_minutes),
            "topics_covered": request.topics_covered
        }

# Global AI service instance
ai_service = AIService()