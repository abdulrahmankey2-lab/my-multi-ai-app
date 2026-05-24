import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def get_multi_ai_responses(question, selected_models, context_chain=False):
    """
    Groq ke free engines se intelligent comparison ya cascade instruction responses nikalna.
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return {"error": "GROQ_API_KEY setting mein missing hai!"}

    client = Groq(api_key=api_key)
    
    # Active Free Models Matrix
    model_mapping = {
        "Meta Llama 3.3": "llama-3.3-70b-specdec",
        "Google Gemma 2": "gemma2-9b-it",
        "Mixtral 8x7B": "mixtral-8x7b-32768"
    }
    
    results = {}
    previous_responses_context = ""

    for ai_name in selected_models:
        model_id = model_mapping.get(ai_name)
        if not model_id:
            continue
            
        try:
            # 🧠 INSTRUCT / CASCADE LOGIC: Agar Auto AI + All AI active hai, to context cascade chalega
            if context_chain and previous_responses_context:
                prompt = (
                    f"Aap ek advanced AI core assistant hain. User ka sawal yeh hai: '{question}'\n\n"
                    f"Aap se pehle dusre AI models ne yeh jawab taiyar kiya hai:\n{previous_responses_context}\n"
                    f"Ab aapka kaam yeh hai ki pichle jawab ko read karein, agar usme koi galti hai to use theek karein, "
                    f"aur usme mazeed naye aur premium points add karke ek ultimate improved version pesh karein."
                )
            else:
                prompt = question

            completion = client.chat.completions.create(
                model=model_id,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.5
            )
            
            response_text = completion.choices[0].message.content
            results[ai_name] = response_text
            
            # Next loop ke liye memory update karna
            previous_responses_context += f"[{ai_name} ka jawab]: {response_text}\n\n"
            
        except Exception as e:
            # Fallback for busy server lines
            try:
                alt_completion = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[{"role": "user", "content": question}]
                )
                results[ai_name] = alt_completion.choices[0].message.content
            except:
                results[ai_name] = f"Error connection timeout."
            
    return results