# OpenAI SDK Agent

A simple Python project that demonstrates how to use the OpenAI API with proper environment management and dependency handling.

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or later
- OpenAI API key (get one from [OpenAI Platform](https://platform.openai.com/api-keys))

### Setup Instructions

1. **Clone or download this project**
   ```bash
   # If you have git, you can clone the repository
   git clone <repository-url>
   cd openSDKAgent
   ```

2. **Activate the virtual environment**
   
   **On Windows:**
   ```powershell
   .venv\Scripts\activate
   ```
   
   **On macOS/Linux:**
   ```bash
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your API key**
   - Open the `.env` file in your project root
   - Replace `your-openai-api-key-here` with your actual OpenAI API key:
   ```
   OPENAI_API_KEY=sk-your-actual-api-key-here
   ```

5. **Run the demo**
   ```bash
   python main.py
   ```

## 📁 Project Structure

```
openSDKAgent/
├── .venv/                 # Python virtual environment
├── .env                   # Environment variables (API keys)
├── main.py               # Main application with OpenAI API demo
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🔧 What This Project Does

The `main.py` script demonstrates:

- **Environment Management**: Loads API keys securely from `.env` file
- **OpenAI API Integration**: Makes a simple chat completion request
- **Error Handling**: Provides clear error messages for common issues
- **Best Practices**: Shows proper client initialization and response handling

### Example Output

When you run the script successfully, you'll see something like:

```
🚀 OpenAI SDK Agent - Starting up...
==================================================
✅ Environment variables loaded successfully
✅ OpenAI client created successfully
🤖 Sending request to OpenAI API...
✅ API request successful!

🤖 OpenAI Response:
------------------------------
Hello! I'm an AI assistant created by OpenAI. I can help you with a wide variety of tasks including answering questions, writing and editing text, coding assistance, creative writing, analysis, problem-solving, and much more. How can I assist you today?
------------------------------

🎉 Demo completed successfully!
```

## 🛠️ Dependencies

This project uses the following key packages:

- **openai** (2.5.0): Official OpenAI Python SDK
- **python-dotenv** (1.1.1): Load environment variables from `.env` files
- **requests** (2.32.5): HTTP library for Python (compatibility)
- **httpx** (0.28.1): Modern HTTP client (used by OpenAI SDK)

## 🔒 Security Notes

- **Never commit your `.env` file** to version control
- **Keep your API keys secure** and don't share them
- **Use environment variables** for all sensitive configuration
- **Consider using different API keys** for development and production

## 🐛 Troubleshooting

### Common Issues

1. **"OpenAI API key not found!" error**
   - Make sure you've set your API key in the `.env` file
   - Ensure the `.env` file is in the project root directory
   - Check that the key doesn't have extra spaces or quotes

2. **"Module not found" errors**
   - Make sure the virtual environment is activated
   - Run `pip install -r requirements.txt` to install dependencies

3. **API request failures**
   - Verify your API key is valid and has sufficient credits
   - Check your internet connection
   - Ensure you're using a supported model (gpt-3.5-turbo is used in this demo)

4. **Unicode/emoji display issues on Windows**
   - The script includes automatic UTF-8 encoding setup for Windows
   - If you still see encoding errors, try running: `chcp 65001` in your terminal

### Getting Help

- Check the [OpenAI API Documentation](https://platform.openai.com/docs)
- Review the [OpenAI Python SDK Documentation](https://github.com/openai/openai-python)
- Ensure your Python version is 3.10 or later

## 📝 Next Steps

Once you have this basic setup working, you can:

- Modify `main.py` to experiment with different prompts and models
- Add more sophisticated error handling and retry logic
- Implement conversation memory or context management
- Build a more complex application using the OpenAI API
- Explore other OpenAI API endpoints (embeddings, fine-tuning, etc.)

## 📄 License

This project is provided as-is for educational and demonstration purposes.
