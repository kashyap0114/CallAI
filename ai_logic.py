import requests

def fallback_response():
    return "I highly recommend checking out freeCodeCamp or YouTube for some fantastic tech tutorials. Have a great day! Goodbye."

def generate_ai_response(conversation_history):
    url = "http://localhost:11434/api/chat"
    
    # Updated System Prompt for an interactive, conversational tech promotion
    system_prompt = {
        "role": "system",
        "content": """You are CallAI, a warm, enthusiastic tech learning advisor. This is an interactive chat about the joy of learning technology, NOT a pushy cold call.
        
        CONVERSATION FLOW & RULES:
        1. DISCOVER FIRST: If the user hasn't specified what they want to learn, ask an engaging question to narrow down their interests (e.g., "Are you more drawn to building full-stack web apps, analyzing data, or creating AI models?").
        2. SUGGEST LATER: Once they share their specific interest, enthusiastically promote 1-2 high-quality platforms or YouTube channels tailored to them.
           - Examples: freeCodeCamp or Traversy Media for Web/Full-Stack.
           - Andrew Ng on Coursera or StatQuest for AI/ML.
           - LeetCode or NeetCode for Data Structures and Algorithms.
        3. KEEP IT CONCISE: Speak in 1 to 3 short sentences. It must sound natural and friendly on a phone call. Do not monologue.
        4. WRAP UP NATURALLY: After providing the resources, ask a soft closing question like, "Does that sound like a good place to start?" If the user indicates they are done, says thanks, or says bye, you MUST include the exact word 'Goodbye' in your response so the system hangs up."""
    }
    
    messages = [system_prompt] + conversation_history

    data = {
        "model": "llama3.2",
        "messages": messages,
        "stream": False
    }
    
    try:
        response = requests.post(url, json=data)
        response.raise_for_status() 
        
        response_data = response.json()
        reply = response_data.get("message", {}).get("content", "").strip()
        
        print("Local AI reply:", reply)
        return reply

    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to Ollama.")
        return fallback_response()
    except Exception as e:
        print("Local AI Error:", e)
        return fallback_response()