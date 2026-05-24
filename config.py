# Duniya bhar ke AI models ki dictionary
# Ismein aap jitne chahein AI models baad mein add kar sakte hain

AI_MODELS = {
    "Google Gemini 1.5 Flash": {
        "model_id": "gemini/gemini-1.5-flash",
        "env_key": "GEMINI_API_KEY",
        "description": "Google ka sabse tez aur free tier wala AI"
    },
    "Meta Llama 3.1 8B (via Groq)": {
        "model_id": "groq/llama-3.1-8b-instant",
        "env_key": "GROQ_API_KEY",
        "description": "Meta ka behtareen open-source model jo bohot fast hai"
    },
    "Mixtral 8x7B (via Groq)": {
        "model_id": "groq/mixtral-8x7b-32768",
        "env_key": "GROQ_API_KEY",
        "description": "Mistral AI ka behtareen model jo coding aur logic mein accha hai"
    }
    # Kal ko OpenAI ya Claude add karna ho, to bas yahan 3 lines aur add karni hain.
}
