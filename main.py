#!/usr/bin/env python3
"""
Bare-bones OpenAI SDK Agent
"""

import os
import sys
import asyncio
from dotenv import load_dotenv
from openai import OpenAI
from agents import Agent, Runner

# Set console encoding to UTF-8 for Windows compatibility
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
    sys.stderr = codecs.getwriter("utf-8")(sys.stderr.detach())


def load_environment():
    """Load OpenAI API key from .env file."""
    load_dotenv()
    api_key = os.getenv('OPENAI_API_KEY')
    
    if not api_key or api_key == 'your-openai-api-key-here':
        print("❌ Error: OpenAI API key not found!")
        print("Please set your OpenAI API key in the .env file.")
        sys.exit(1)
    
    return api_key


# def basic_openai_demo(api_key):
#     """Basic OpenAI API demonstration."""
#     print("🚀 Basic OpenAI Demo")
#     print("=" * 30)
    
#     client = OpenAI(api_key=api_key)
    
#     try:
#         response = client.chat.completions.create(
#             model="gpt-3.5-turbo",
#             messages=[{"role": "user", "content": "Say hello in one sentence."}],
#             max_tokens=50
#         )
        
#         print("✅ OpenAI Response:")
#         print(response.choices[0].message.content)
        
#     except Exception as e:
#         print(f"❌ Error: {e}")


async def agent_demo():
    """Basic agent demonstration."""
    print("\n🤖 Agent Demo")
    print("=" * 30)
    
    # Create agent
    int1="You are a helpful assistant. Respond in all CAPS."
    agent = Agent(
        name="Assistant", 
        instructions=int1,
        model="gpt-4o-mini"
    )
    
    print(f"Agent: {agent.name}")
    
    # Test agent
    try:
        response = await Runner.run(agent, "Hello, tell me a joke about rain?")
        print(f"Agent Response: {response}")
    except Exception as e:
        print(f"❌ Agent Error: {e}")


async def main():
    """Main function."""
    # Load API key
    api_key = load_environment()
    
    # Run basic OpenAI demo
    # basic_openai_demo(api_key)
    
    # Run agent demo
    await agent_demo()
    
    print("\n🎉 All demos completed!")


if __name__ == "__main__":
    asyncio.run(main())