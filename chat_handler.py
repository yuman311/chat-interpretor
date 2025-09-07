"""
Chat handler module for managing conversations with the LLM.
Supports both general chat and code generation requests.
"""

import os
import google.generativeai as genai
from typing import Optional, Dict, Any, List
import json


class ChatHandler:
    """Handles chat interactions and code generation using Google Gemini."""
    
    def __init__(self):
        """Initialize the chat handler with Gemini API."""
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY environment variable is required")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
        # System prompt for the assistant
        self.system_prompt = """You are a helpful AI assistant that can both chat and write Python code.

When users ask you to analyze data, create visualizations, or perform data operations:
1. Write Python code to accomplish the task
2. Use libraries like pandas, matplotlib, seaborn, plotly, numpy as needed
3. Always wrap your code in triple backticks with 'python' language identifier
4. Make sure your code is complete and executable
5. Include appropriate comments in your code
6. Handle errors gracefully
7. When working with uploaded CSV files, assume they are available in the current directory

For general conversation, respond naturally and helpfully.

Example code format:
```python
import pandas as pd
import matplotlib.pyplot as plt

# Load and analyze the data
df = pd.read_csv('data.csv')
print(df.head())
```
"""
    
    def extract_code_from_response(self, response: str) -> Optional[str]:
        """Extract Python code from the response."""
        lines = response.split('\n')
        code_lines = []
        in_code_block = False
        
        for line in lines:
            if line.strip().startswith('```python'):
                in_code_block = True
                continue
            elif line.strip() == '```' and in_code_block:
                in_code_block = False
                break
            elif in_code_block:
                code_lines.append(line)
        
        if code_lines:
            return '\n'.join(code_lines)
        return None
    
    def is_code_request(self, message: str) -> bool:
        """Determine if the user is asking for code execution."""
        code_keywords = [
            'analyze', 'plot', 'graph', 'chart', 'visualize', 'calculate',
            'show', 'display', 'create', 'generate', 'load', 'read',
            'statistics', 'mean', 'median', 'correlation', 'regression',
            'histogram', 'scatter', 'bar chart', 'line plot', 'data'
        ]
        
        message_lower = message.lower()
        return any(keyword in message_lower for keyword in code_keywords)
    
    async def generate_response(self, message: str, csv_files: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Generate response from the LLM.
        
        Args:
            message: User's message
            csv_files: List of available CSV files
            
        Returns:
            Dict with 'text' and optional 'code' keys
        """
        try:
            # Prepare context about available files
            file_context = ""
            if csv_files:
                file_context = f"\n\nAvailable CSV files: {', '.join(csv_files)}"
            
            # Create the full prompt
            full_prompt = f"{self.system_prompt}\n\nUser message: {message}{file_context}"
            
            # Generate response
            response = self.model.generate_content(full_prompt)
            response_text = response.text
            
            # Extract code if present
            code = self.extract_code_from_response(response_text)
            
            result = {"text": response_text}
            if code:
                result["code"] = code
                
            return result
            
        except Exception as e:
            return {
                "text": f"Error generating response: {str(e)}",
                "error": True
            }
    
    async def chat(self, message: str, csv_files: Optional[List[str]] = None) -> Dict[str, Any]:
        """Main chat interface."""
        return await self.generate_response(message, csv_files)