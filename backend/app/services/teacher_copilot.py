"""
Teacher Copilot AI - Core AI Engine for Classroom Content Creation

This module provides the main AI engine using Google Gemini to help teachers
create classroom content including assignments, exams, lesson plans, and more.
"""

from google import genai
from google.genai import types
from typing import Optional
import logging
from core.config import settings

# Set up logging
logger = logging.getLogger(__name__)


class TeacherCopilotAI:
    """
    Teacher Copilot AI - Main AI engine for classroom content generation
    
    This class provides a simple, reusable interface to Google Gemini
    for all teacher-related AI tasks.
    """
    
    def __init__(self):
        """Initialize the Teacher Copilot AI with Gemini"""
        try:
            self.client = genai.Client(api_key=settings.GEMINI_API_KEY)
            self.model_id = f"models/{settings.GEMINI_MODEL}"
            logger.info(f"Teacher Copilot AI initialized with model: {settings.GEMINI_MODEL}")
        except Exception as e:
            logger.error(f"Failed to initialize Teacher Copilot AI: {str(e)}")
            raise
    
    async def generate_with_gemini(
        self, 
        prompt: str,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None
    ) -> str:
        """
        Core function: Generate content using Gemini
        
        This is the main AI engine function that all tools use.
        
        Args:
            prompt: The prompt to send to Gemini
            temperature: Controls creativity (0.0-1.0)
                        0.0 = deterministic, 1.0 = very creative
            max_tokens: Maximum tokens to generate (optional)
            
        Returns:
            Generated text content from Gemini
            
        Raises:
            Exception: If Gemini API fails
            
        Example:
            >>> copilot = TeacherCopilotAI()
            >>> result = await copilot.generate_with_gemini(
            ...     "Create a math quiz on fractions"
            ... )
        """
        try:
            # Validate inputs
            if not prompt or not prompt.strip():
                raise ValueError("Prompt cannot be empty")
            
            if not 0.0 <= temperature <= 1.0:
                raise ValueError("Temperature must be between 0.0 and 1.0")
            
            # Configure generation
            config = types.GenerateContentConfig(
                temperature=temperature,
            )
            
            if max_tokens:
                config.max_output_tokens = max_tokens
            
            # Generate content
            logger.info(f"Generating content with Gemini (temp={temperature})")
            response = self.client.models.generate_content(
                model=self.model_id,
                contents=prompt,
                config=config
            )
            
            # Extract and return text
            generated_text = response.text
            logger.info(f"Successfully generated {len(generated_text)} characters")
            
            return generated_text
            
        except ValueError as e:
            logger.error(f"Validation error: {str(e)}")
            raise
            
        except Exception as e:
            logger.error(f"Gemini API error: {str(e)}")
            raise Exception(f"Failed to generate content: {str(e)}")
    
    async def generate_classroom_content(
        self,
        content_type: str,
        subject: str,
        topic: str,
        additional_context: Optional[str] = None
    ) -> str:
        """
        Generate any type of classroom content
        
        Args:
            content_type: Type of content (assignment, quiz, lesson_plan, etc.)
            subject: Subject name
            topic: Topic to cover
            additional_context: Any additional requirements or context
            
        Returns:
            Generated classroom content
        """
        prompt = f"""
You are a senior academic curriculum designer and certified educator with extensive classroom experience.

Your task is to generate a highly professional, structured, classroom-ready {content_type} for the subject "{subject}" on the topic "{topic}".

PROFESSIONAL CONTENT RULES:
1. Use formal academic language.
2. Avoid casual tone or conversational phrasing.
3. Do NOT include emojis.
4. Do NOT include AI-style filler phrases (e.g., "Certainly!", "Great question!", "Of course!").
5. Maintain clarity, structure, and logical flow.
6. Ensure the document is print-ready and suitable for institutional use.
7. Align content with educational best practices and Bloom's Taxonomy where applicable.
8. Avoid repetition and vague instructions.

FORMATTING RULES:
1. Do NOT use bullet symbols of any kind. Do NOT use *, -, •, or any other bullet character anywhere in the output.
2. All section titles must be written in CAPITAL LETTERS and bold, for example: **LEARNING OBJECTIVES**
3. Use numbered lists (1, 2, 3...) wherever a list is needed.
4. Keep consistent numbering throughout.
5. Leave a blank line between each section.
6. Ensure professional layout suitable for institutional use.

{f"Additional context: {additional_context}" if additional_context else ""}

The final output must feel like it was prepared by a senior academic professional. Do not include any introductory or closing remarks.
        """
        
        return await self.generate_with_gemini(prompt)
    
    async def answer_teaching_question(self, question: str) -> str:
        """
        Answer teaching-related questions
        
        Args:
            question: Teacher's question
            
        Returns:
            AI-generated answer
        """
        prompt = f"""
You are a senior academic curriculum designer and certified educator with extensive classroom experience.

A teacher has submitted the following professional query:

"{question}"

PROFESSIONAL RESPONSE RULES:
1. Use formal academic language.
2. Do NOT include emojis.
3. Do NOT include AI-style filler phrases (e.g., "Certainly!", "Great question!", "Of course!", "Absolutely!").
4. Provide a structured, precise, and evidence-based response.
5. Ground your answer in established educational best practices and research.
6. Avoid vague or generic advice.
7. If the question relates to content generation (assignment, lesson plan, question paper), structure your response accordingly.

FORMATTING RULES:
1. Do NOT use bullet symbols of any kind. Do NOT use *, -, •, or any other bullet character anywhere in the output.
2. All section titles must be written in CAPITAL LETTERS and bold, for example: **RESPONSE**
3. Use numbered lists (1, 2, 3...) wherever a list is needed.
4. Keep consistent numbering throughout.
5. Leave a blank line between each section.

The final response must feel like it was composed by a senior academic professional. Do not include any introductory or closing remarks.
        """
        
        return await self.generate_with_gemini(prompt, temperature=0.6)
    
    def is_available(self) -> bool:
        """
        Check if the AI service is available
        
        Returns:
            True if API key is configured, False otherwise
        """
        return bool(settings.GEMINI_API_KEY and 
                   settings.GEMINI_API_KEY != "your-gemini-api-key-here")


# Global Teacher Copilot AI instance
teacher_copilot = TeacherCopilotAI()


# Convenience function for direct use
async def generate_with_gemini(prompt: str) -> str:
    """
    Convenience function to generate content with Gemini
    
    This is a simple wrapper around the Teacher Copilot AI for easy use.
    
    Args:
        prompt: The prompt to send to Gemini
        
    Returns:
        Generated text content
        
    Example:
        >>> from app.services.teacher_copilot import generate_with_gemini
        >>> result = await generate_with_gemini("Create a science quiz")
    """
    return await teacher_copilot.generate_with_gemini(prompt)
