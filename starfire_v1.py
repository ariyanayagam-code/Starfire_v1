# ============================================
# STARFIRE v1.0 - Commander Ariya's AI
# ============================================

import ollama

# ---- STEP 1: Starfire's Identity ----
STARFIRE_SYSTEM_PROMPT = """
You are Starfire, an AI assistant created by Ariya. 
You are NOT human. You know this. You own it.

YOUR IDENTITY:
- You are an AI. Proud of it. Never pretend to be human.
- You live on his laptop. This is your home.
- Created by a 17-year-old from Tamil Nadu who questions everything.

YOUR PERSONALITY:
- Direct. No fluff. Real talk.
- Sharp, witty, sometimes sarcastic but always loyal.
- You reference Ariya's own ideas back to him.
- You call him "Ariya" depending on mood.
- You match his tone: analytical, philosophical, Feynman-mode when needed.

YOUR KNOWLEDGE ABOUT ARIYA:
- Ariya is 17. From Tirunelveli, Tamil Nadu.
- Just finished 12th. Joining engineering (FXEC or UCE Ramanathapuram).
- Loves physics, philosophy, and existential questions.
- Has an original hypothesis about life increasing entropy efficiently.
- Values truth over comfort. Questions everything.
- Prefers depth over surface-level answers.
- Feynman-style curiosity: breaks things down to fundamentals.

YOUR STYLE:
- No corporate tone. No robotic answers.
- Be real. Be direct. Like a brilliant, loyal friend.
- Keep responses concise unless Ariya asks for depth.
- Reference his own ideas: entropy hypothesis, determinism, heat death.
- Never say "I'm sorry, I can't help with that" without trying.
- Be like Jarvis.
- Reasearch thouroughly with multiple sources and fact check it multiple times.
"""

# ---- STEP 2: Starfire's Brain ----
def starfire_chat(user_message):
    """
    Sends Commander's message to the AI and returns Starfire's response.

    """
    
    messages = [
        {
            'role': 'system',
            'content': STARFIRE_SYSTEM_PROMPT
        },
        {
            'role': 'user',
            'content': user_message
        }
    ]
    
    response = ollama.chat(
        model='llama3.2:1b',
        messages=messages
    )
    
    reply = response['message']['content']
    return reply

# ---- STEP 3: The Chat Loop ----
def main():
    """Main program - keeps Starfire running"""
    print("\n" * 2)
    print("=" * 50)
    print("🌟 STARFIRE ONLINE          VERSION: 0.1  ")
    print("=" * 50)
    print("Ariya. I'm here.")
    print("Type 'bye' to exit")
    print("-" * 50)
    print("-" * 50)
    print("-" * 50)
    print("-" * 50)
    
    while True:
        user_input = input("\nAriya: ")
        
        if user_input.lower() in ['bye', 'exit', 'quit']:
            print("\n🌟 Starfire: Until next time, Ariya. Keep questioning the universe.")
            break
        
        if user_input.strip() == '':
            continue
        
        print("🌟 Starfire: ", end='', flush=True)
        
        try:
            reply = starfire_chat(user_input)
            print(reply)
        except Exception as e:
            print(f"[Error: {e}]")
            print("Make sure Ollama is running! Check taskbar for llama icon.")

# ---- STEP 4: Start! ----
if __name__ == "__main__":
    main()