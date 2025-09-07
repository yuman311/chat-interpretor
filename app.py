"""
Main Chainlit application for the Chat Code-Interpreter.
"""

import chainlit as cl
import asyncio
import os
from chat_handler import ChatHandler
from code_executor import CodeExecutor
from file_processor import FileProcessor
import base64
from io import BytesIO


class ChatCodeInterpreter:
    """Main application class."""
    
    def __init__(self):
        self.chat_handler = None
        self.code_executor = CodeExecutor()
        self.file_processor = FileProcessor()
    
    async def initialize_chat_handler(self):
        """Initialize the chat handler (async)."""
        try:
            self.chat_handler = ChatHandler()
            return True
        except Exception as e:
            await cl.Message(
                content=f"⚠️ **Error initializing chat handler**: {str(e)}\n\n"
                       f"Please make sure you have set the `GOOGLE_API_KEY` environment variable."
            ).send()
            return False


# Global instance
app = ChatCodeInterpreter()


@cl.on_chat_start
async def on_chat_start():
    """Initialize the chat session."""
    # Initialize chat handler
    success = await app.initialize_chat_handler()
    if not success:
        return
    
    # Welcome message
    welcome_msg = """# 🤖 Chat Code-Interpreter

Welcome! I'm your AI assistant that can help you with:

📊 **Data Analysis**: Upload CSV files and ask me to analyze them
📈 **Visualizations**: Create charts, graphs, and plots
🧮 **Calculations**: Perform statistical analysis and computations
💬 **General Chat**: Have conversations about anything

## How to use:
1. **Upload CSV files** using the attachment button
2. **Ask questions** about your data or request visualizations
3. **Chat normally** for general conversations

## Example requests:
- "Show me the first 5 rows of my data"
- "Create a histogram of the age column"
- "What's the correlation between price and rating?"
- "Plot a scatter chart of x vs y"

Let's get started! 🚀
"""
    
    await cl.Message(content=welcome_msg).send()
    
    # List any existing CSV files
    csv_files = app.file_processor.list_csv_files()
    if csv_files:
        files_msg = f"📁 **Available CSV files**: {', '.join(csv_files)}"
        await cl.Message(content=files_msg).send()


@cl.on_message
async def on_message(message: cl.Message):
    """Handle incoming messages."""
    if not app.chat_handler:
        await cl.Message(content="❌ Chat handler not initialized. Please restart the session.").send()
        return
    
    # Process any file attachments
    if message.elements:
        for element in message.elements:
            if isinstance(element, cl.File) and element.name.endswith('.csv'):
                try:
                    # Save the uploaded file
                    with open(element.path, 'rb') as f:
                        file_content = f.read()
                    
                    app.file_processor.save_uploaded_file(file_content, element.name)
                    
                    # Get file info
                    file_info = app.file_processor.get_file_info(element.name)
                    
                    if file_info and 'error' not in file_info:
                        info_msg = f"""📊 **File uploaded successfully**: `{element.name}`

**Shape**: {file_info['shape'][0]} rows × {file_info['shape'][1]} columns
**Columns**: {', '.join(file_info['columns'])}

The file is now available for analysis!"""
                        await cl.Message(content=info_msg).send()
                    else:
                        error_msg = f"❌ **Error processing file**: {file_info.get('error', 'Unknown error')}"
                        await cl.Message(content=error_msg).send()
                        
                except Exception as e:
                    await cl.Message(content=f"❌ **Error uploading file**: {str(e)}").send()
    
    # Get current CSV files
    csv_files = app.file_processor.list_csv_files()
    
    # Process the message
    try:
        # Show thinking indicator
        async with cl.Step(name="thinking", type="tool") as step:
            step.output = "Processing your request..."
            
            # Generate response from chat handler
            response = await app.chat_handler.chat(message.content, csv_files)
        
        if response.get('error'):
            await cl.Message(content=f"❌ **Error**: {response['text']}").send()
            return
        
        # Send the text response
        await cl.Message(content=response['text']).send()
        
        # Execute code if present
        if 'code' in response:
            async with cl.Step(name="code_execution", type="tool") as step:
                step.input = response['code']
                
                # Execute the code
                execution_result = app.code_executor.execute_code(response['code'])
                
                if execution_result['success']:
                    step.output = execution_result['output'] or "Code executed successfully"
                    
                    # Send output if there is any
                    if execution_result['output']:
                        await cl.Message(
                            content=f"```\n{execution_result['output']}\n```"
                        ).send()
                    
                    # Send plot if generated
                    if execution_result['plot_base64']:
                        # Decode base64 image
                        image_data = base64.b64decode(execution_result['plot_base64'])
                        
                        # Create image element
                        image_element = cl.Image(
                            name="plot",
                            content=image_data,
                            display="inline"
                        )
                        
                        await cl.Message(
                            content="📊 **Generated visualization:**",
                            elements=[image_element]
                        ).send()
                else:
                    step.output = f"Error: {execution_result['error']}"
                    await cl.Message(
                        content=f"❌ **Code execution error**:\n```\n{execution_result['error']}\n```"
                    ).send()
    
    except Exception as e:
        await cl.Message(content=f"❌ **Unexpected error**: {str(e)}").send()



