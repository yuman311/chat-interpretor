"""
File processing module for handling CSV uploads and file management.
"""

import pandas as pd
import os
from typing import Dict, Any, List, Optional
import shutil


class FileProcessor:
    """Handles file uploads and CSV processing."""
    
    def __init__(self, upload_dir: str = "uploads"):
        """Initialize the file processor."""
        self.upload_dir = upload_dir
        self._ensure_upload_dir()
    
    def _ensure_upload_dir(self):
        """Ensure the upload directory exists."""
        if not os.path.exists(self.upload_dir):
            os.makedirs(self.upload_dir)
    
    def save_uploaded_file(self, file_content: bytes, filename: str) -> str:
        """
        Save an uploaded file to the upload directory.
        
        Args:
            file_content: The file content as bytes
            filename: Name of the file
            
        Returns:
            Path to the saved file
        """
        file_path = os.path.join(self.upload_dir, filename)
        
        with open(file_path, 'wb') as f:
            f.write(file_content)
        
        # Also copy to current directory for easy access by code
        shutil.copy2(file_path, filename)
        
        return file_path
    
    def list_csv_files(self) -> List[str]:
        """List all CSV files in the upload directory and current directory."""
        csv_files = []
        
        # Check current directory
        for file in os.listdir('.'):
            if file.endswith('.csv'):
                csv_files.append(file)
        
        # Check upload directory
        if os.path.exists(self.upload_dir):
            for file in os.listdir(self.upload_dir):
                if file.endswith('.csv') and file not in csv_files:
                    csv_files.append(file)
        
        return csv_files
    
    def get_file_info(self, filename: str) -> Optional[Dict[str, Any]]:
        """
        Get information about a CSV file.
        
        Args:
            filename: Name of the CSV file
            
        Returns:
            Dictionary with file information or None if file doesn't exist
        """
        try:
            # Try current directory first
            if os.path.exists(filename):
                df = pd.read_csv(filename)
            elif os.path.exists(os.path.join(self.upload_dir, filename)):
                df = pd.read_csv(os.path.join(self.upload_dir, filename))
            else:
                return None
            
            return {
                "filename": filename,
                "shape": df.shape,
                "columns": df.columns.tolist(),
                "dtypes": df.dtypes.to_dict(),
                "head": df.head().to_dict(),
                "null_counts": df.isnull().sum().to_dict()
            }
            
        except Exception as e:
            return {
                "filename": filename,
                "error": f"Error reading file: {str(e)}"
            }
    
    def validate_csv_file(self, filename: str) -> Dict[str, Any]:
        """
        Validate a CSV file.
        
        Args:
            filename: Name of the CSV file
            
        Returns:
            Validation results
        """
        try:
            # Check if file exists
            file_path = filename
            if not os.path.exists(file_path):
                file_path = os.path.join(self.upload_dir, filename)
                if not os.path.exists(file_path):
                    return {"valid": False, "error": "File not found"}
            
            # Try to read the CSV
            df = pd.read_csv(file_path)
            
            return {
                "valid": True,
                "rows": len(df),
                "columns": len(df.columns),
                "size_mb": os.path.getsize(file_path) / (1024 * 1024),
                "has_headers": True  # Assuming first row is header
            }
            
        except Exception as e:
            return {
                "valid": False,
                "error": f"Error validating CSV: {str(e)}"
            }
    
    def cleanup_old_files(self, max_files: int = 10):
        """Clean up old files to prevent storage overflow."""
        try:
            csv_files = self.list_csv_files()
            if len(csv_files) > max_files:
                # Sort by modification time and remove oldest
                files_with_time = []
                for file in csv_files:
                    try:
                        mtime = os.path.getmtime(file)
                        files_with_time.append((file, mtime))
                    except:
                        continue
                
                files_with_time.sort(key=lambda x: x[1])
                files_to_remove = files_with_time[:-max_files]
                
                for file, _ in files_to_remove:
                    try:
                        os.remove(file)
                        upload_path = os.path.join(self.upload_dir, file)
                        if os.path.exists(upload_path):
                            os.remove(upload_path)
                    except:
                        continue
        except Exception:
            pass  # Silently fail cleanup