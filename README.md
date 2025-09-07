# 🤖 Chat Code-Interpreter

A powerful AI-powered chat application that combines conversational AI with code execution capabilities, built using Chainlit and Google's Gemini 2.0 Flash model.

## ✨ Features

- **🧠 AI Chat Interface**: Natural language conversations with Google Gemini 2.0 Flash
- **📊 Data Analysis**: Upload CSV files and perform data analysis with AI-generated code
- **📈 Visualizations**: Create charts, graphs, and plots automatically
- **🔧 Code Execution**: Safe Python code execution environment
- **📁 File Management**: Upload and process CSV files seamlessly
- **🎨 Modern UI**: Clean and intuitive interface built with Chainlit

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Google API Key (free from [Google AI Studio](https://aistudio.google.com))

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd chat-code-interpreter
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   export GOOGLE_API_KEY="your_google_api_key_here"
   ```

4. **Run the application**
   ```bash
   chainlit run app.py --port 5000 --host 0.0.0.0
   ```

5. **Access the application**
   Open your browser and navigate to `http://localhost:5000`

## 🐳 Docker Deployment

### Build and run with Docker

1. **Build the Docker image**
   ```bash
   docker build -t chat-code-interpreter .
   ```

2. **Run the container**
   ```bash
   
   docker run -p 3000:3000 -e GOOGLE_API_KEY="AIzaSyCNZAmsqHP9Oiv3EkoN99sA589e1hxDUcU" chat-code-interpreter

   ```
3. **Access the application**
   Navigate to `http://localhost:5000`

## 📊 Usage Examples

### Data Analysis
- "Show me the first 5 rows of my data"
- "What are the basic statistics of the dataset?"
- "Calculate the correlation between columns"

### Visualizations
- "Create a histogram of the age column"
- "Plot a scatter chart of x vs y"
- "Show me a bar chart of sales by category"

### General Chat
- "How does machine learning work?"
- "Explain the difference between mean and median"
- "What's the best way to clean data?"

## 🏗️ Architecture

The application is built with a modular architecture:

```
├── app.py                 # Main Chainlit application
├── chat_handler.py        # AI chat logic using Google Gemini
├── code_executor.py       # Safe Python code execution
├── file_processor.py      # CSV file upload and processing
├── requirements.txt       # Python dependencies
└── Dockerfile            # Container configuration
```

### Core Components

- **ChatHandler**: Manages AI conversations using Google Gemini 2.0 Flash
- **CodeExecutor**: Safely executes Python code in an isolated environment
- **FileProcessor**: Handles CSV file uploads and data processing
- **Chainlit UI**: Provides the web interface for chat and file uploads

## 🛠️ Technology Stack

- **Frontend**: Chainlit (Web UI Framework)
- **Backend**: Python + FastAPI (via Chainlit)
- **AI Model**: Google Gemini 2.0 Flash
- **Data Processing**: Pandas, NumPy
- **Visualizations**: Matplotlib, Seaborn, Plotly
- **Containerization**: Docker

## 🔒 Security Features

- **Sandboxed Execution**: Code runs in a controlled environment
- **Input Validation**: All user inputs are validated and sanitized
- **Error Handling**: Comprehensive error handling prevents crashes
- **Resource Limits**: Execution timeouts prevent infinite loops

## 📝 Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GOOGLE_API_KEY` | Google AI Studio API key | Yes |

## 🔧 Development

### Local Development Setup

1. **Clone and install**
   ```bash
   git clone <repo-url>
   cd chat-code-interpreter
   pip install -r requirements.txt
   ```

2. **Set environment variables**
   ```bash
   export GOOGLE_API_KEY="your_key"
   ```

3. **Run in development mode**
   ```bash
   chainlit run app.py -w --port 5000
   ```

### File Structure

```
chat-code-interpreter/
├── app.py                 # Main application entry point
├── chat_handler.py        # AI chat functionality
├── code_executor.py       # Code execution engine
├── file_processor.py      # File handling utilities
├── requirements.txt       # Python dependencies
├── Dockerfile            # Docker configuration
├── README.md             # Project documentation
└── uploads/              # Directory for uploaded files
```

## 🎯 Use Cases

- **Data Scientists**: Quick data exploration and visualization
- **Students**: Learning data analysis and Python programming
- **Analysts**: Rapid prototyping of data insights
- **Researchers**: Interactive data investigation
- **Educators**: Teaching data science concepts

## 📚 API Documentation

### Core Functions

#### ChatHandler
- `chat()`: Main chat interface
- `generate_response()`: Generate AI responses
- `extract_code_from_response()`: Extract Python code from AI responses

#### CodeExecutor
- `execute_code()`: Safely execute Python code
- `capture_plots()`: Capture matplotlib visualizations

#### FileProcessor
- `save_uploaded_file()`: Save uploaded CSV files
- `get_file_info()`: Get metadata about CSV files
- `list_csv_files()`: List available datasets

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🆘 Support

For support and questions:
- Create an issue on GitHub
- Check the documentation
- Review the code examples

## 🔄 Version History

- **v1.0.0**: Initial release with basic chat and code execution
- Features: AI chat, CSV upload, code execution, visualizations

---

**Built with ❤️ using Chainlit and Google Gemini**

<!-- AIzaSyCNZAmsqHP9Oiv3EkoN99sA589e1hxDUcU -->