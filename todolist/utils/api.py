import os
import time
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

def get_api_client():
    """Retrieves the OpenAI client instance if a valid API key is present."""
    api_key = os.getenv("OPENAI_API_KEY")
    api_base = os.getenv("OPENAI_API_BASE")
    
    if not api_key or api_key.strip() == "" or api_key == "your_api_key_here":
        return None
    
    try:
        if api_base:
            return OpenAI(api_key=api_key, base_url=api_base)
        return OpenAI(api_key=api_key)
    except Exception as e:
        print(f"Error initializing OpenAI client: {e}")
        return None

def query_ai_stream(prompt: str, system_prompt: str = "You are a helpful AI campus assistant for SmartCampusAI.", model: str = None, chat_history: list = None):
    """
    Queries the AI model and yields response chunks for Streamlit st.write_stream.
    If no API key is set, returns an informative mock response chunk-by-chunk.
    """
    if not model:
        model = st.session_state.get("model_name", os.getenv("MODEL_NAME", "gpt-4o-mini"))
        
    client = get_api_client()
    
    if not client:
        # Custom mock responder to show when the application is run out-of-the-box
        mock_response = (
            "👋 **Welcome to the SmartCampusAI Assistant!**\n\n"
            "This application is running in **Demo Mode** because a valid `OPENAI_API_KEY` was not detected in the `.env` file.\n\n"
            "### How to Enable Live AI:\n"
            "1. Open the project root folder.\n"
            "2. Edit the `.env` file.\n"
            "3. Replace `your_api_key_here` with your actual OpenAI API Key.\n"
            "4. Save the file and query again!\n\n"
            f"**Demo Response to your prompt** (*'{prompt}'*):\n"
            "In a production deployment, I would process this prompt and give you campus navigation tips, research support, schedule planning, or administrative advice instantly!"
        )
        for word in mock_response.split(" "):
            yield word + " "
            time.sleep(0.04)
        return

    # Build messages payload
    messages = [{"role": "system", "content": system_prompt}]
    
    # Inject conversational history if available (limit to last 5 exchanges to save tokens)
    if chat_history:
        for chat in chat_history[-5:]:
            messages.append({"role": "user", "content": chat["question"]})
            messages.append({"role": "assistant", "content": chat["answer"]})
            
    messages.append({"role": "user", "content": prompt})
    
    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            stream=True
        )
        for chunk in response:
            if chunk.choices and chunk.choices[0].delta.content is not None:
                yield chunk.choices[0].delta.content
    except Exception as e:
        error_response = (
            f"⚠️ **API Connection Error:**\n"
            f"`{str(e)}`\n\n"
            "Please double check that your API key is correct, has active credits, and that you are connected to the internet."
        )
        for word in error_response.split(" "):
            yield word + " "
            time.sleep(0.04)
