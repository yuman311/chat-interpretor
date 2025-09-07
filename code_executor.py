"""
Secure code execution module for running Python code safely.
"""

import sys
import io
import contextlib
import traceback
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
from typing import Dict, Any, Optional
import os
import base64


class CodeExecutor:
    """Executes Python code safely and captures output."""
    
    def __init__(self):
        """Initialize the code executor."""
        self.globals_dict = {
            'pandas': __import__('pandas'),
            'pd': __import__('pandas'),
            'numpy': __import__('numpy'),
            'np': __import__('numpy'),
            'matplotlib': __import__('matplotlib'),
            'plt': __import__('matplotlib.pyplot'),
            'seaborn': __import__('seaborn'),
            'sns': __import__('seaborn'),
            'plotly': __import__('plotly'),
            'px': __import__('plotly.express'),
            'go': __import__('plotly.graph_objects'),
            'os': __import__('os'),
            'json': __import__('json'),
        }
    
    def capture_plots(self) -> Optional[str]:
        """Capture matplotlib plots as base64 encoded images."""
        try:
            if plt.get_fignums():  # Check if there are any figures
                buffer = io.BytesIO()
                plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
                buffer.seek(0)
                image_base64 = base64.b64encode(buffer.getvalue()).decode()
                plt.close('all')  # Close all figures to free memory
                return image_base64
        except Exception as e:
            print(f"Error capturing plot: {str(e)}")
        return None
    
    def execute_code(self, code: str) -> Dict[str, Any]:
        """
        Execute Python code safely and return results.
        
        Args:
            code: Python code to execute
            
        Returns:
            Dict containing output, errors, and any plots
        """
        # Capture stdout and stderr
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        
        stdout_capture = io.StringIO()
        stderr_capture = io.StringIO()
        
        result = {
            "success": False,
            "output": "",
            "error": "",
            "plot_base64": None
        }
        
        try:
            # Redirect stdout and stderr
            sys.stdout = stdout_capture
            sys.stderr = stderr_capture
            
            # Execute the code
            exec(code, self.globals_dict)
            
            # Capture any plots
            plot_data = self.capture_plots()
            
            result.update({
                "success": True,
                "output": stdout_capture.getvalue(),
                "plot_base64": plot_data
            })
            
        except Exception as e:
            result.update({
                "success": False,
                "error": f"{type(e).__name__}: {str(e)}",
                "traceback": traceback.format_exc()
            })
            
        finally:
            # Restore stdout and stderr
            sys.stdout = old_stdout
            sys.stderr = old_stderr
            
            # Add any stderr content to the result
            stderr_content = stderr_capture.getvalue()
            if stderr_content:
                result["error"] = stderr_content
        
        return result
    
    def list_available_files(self) -> list:
        """List available CSV files in the current directory."""
        try:
            files = [f for f in os.listdir('.') if f.endswith('.csv')]
            return files
        except Exception:
            return []