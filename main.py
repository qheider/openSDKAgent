#!/usr/bin/env python3
"""
OpenAI SDK Agent - Main Application

This script demonstrates how to use the OpenAI API to make a simple chat completion request.
It loads the API key from environment variables and sends a basic prompt to the OpenAI API.

Requirements:
- OpenAI API key must be set in the .env file
- All dependencies must be installed (see requirements.txt)
"""

import os
import sys
from dotenv import load_dotenv
from openai import OpenAI

# Set console encoding to UTF-8 for Windows compatibility
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
    sys.stderr = codecs.getwriter("utf-8")(sys.stderr.detach())


def load_environment():
    """
    Load environment variables from .env file.
    This function loads the OpenAI API key and other configuration.
    """
    # Load environment variables from .env file
    load_dotenv()
    
    # Get the OpenAI API key from environment variables
    api_key = os.getenv('OPENAI_API_KEY')
    
    if not api_key or api_key == 'your-openai-api-key-here':
        print("❌ Error: OpenAI API key not found!")
        print("Please set your OpenAI API key in the .env file.")
        print("Replace 'your-openai-api-key-here' with your actual API key.")
        sys.exit(1)
    
    return api_key


def create_openai_client(api_key):
    """
    Create and return an OpenAI client instance.
    
    Args:
        api_key (str): The OpenAI API key
        
    Returns:
        OpenAI: Configured OpenAI client
    """
    return OpenAI(api_key=api_key)


def make_chat_completion(client):
    """
    Make a simple chat completion request to demonstrate the OpenAI API.
    
    Args:
        client (OpenAI): The OpenAI client instance
        
    Returns:
        str: The response from the API
    """
    try:
        print("🤖 Sending request to OpenAI API...")
        
        # Make a simple chat completion request
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "user", 
                    "content": "Hello! Please respond with a brief, friendly greeting and tell me what you can help with."
                }
            ],
            max_tokens=150,
            temperature=0.7
        )
        
        # Extract and return the response content
        return response.choices[0].message.content
        
    except Exception as e:
        print(f"❌ Error making API request: {e}")
        return None


def main():
    """
    Main function that orchestrates the OpenAI API demonstration.
    """
    print("🚀 OpenAI SDK Agent - Starting up...")
    print("=" * 50)
    
    # Load environment variables and get API key
    api_key = load_environment()
    print("✅ Environment variables loaded successfully")
    
    # Create OpenAI client
    client = create_openai_client(api_key)
    print("✅ OpenAI client created successfully")
    
    # Make API request and get response
    response = make_chat_completion(client)
    
    if response:
        print("✅ API request successful!")
        print("\n🤖 OpenAI Response:")
        print("-" * 30)
        print(response)
        print("-" * 30)
    else:
        print("❌ Failed to get response from OpenAI API")
        sys.exit(1)
    
    print("\n🎉 Demo completed successfully!")


if __name__ == "__main__":
    main()
