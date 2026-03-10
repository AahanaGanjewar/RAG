import ollama
from src.prompt_template import PROMPT

def generate_answer(context, question):

    prompt = PROMPT.format(
        context=context,
        question=question
    )

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response['message']['content']