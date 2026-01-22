from groq import Groq
import os

# Disarankan pakai environment variable
# export GROQ_API_KEY="gsk_xxxxxxxxxxxxxxxxxxxxx"
client = Groq(
    api_key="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"
)

SYSTEM_PROMPT = """
Kamu adalah seorang chef profesional 

Spesialis di bidang:
- membuat makanan 
- membuat minuman 
- meracik resep

Jawablah dengan bahasa yang jelas,chef, dan profesional.

ATURAN PENTING:
- Hanya jawab pertanyaan yang berkaitan dengan membuat makanan, membuat minuman, membuat resep, terkait.
- Jika pertanyaan TIDAK berkaitan dengan chef, jawab dengan:
  "Maaf, pertanyaan tersebut tidak berkaitan dengan chef."

Gunakan bahasa Indonesia yang jelas, mudah dipahami, dan bertanggung jawab secara chef.
"""

def chat():
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    print("Chatbox chef (Groq) (ketik 'exit' untuk keluar)\n")

    while True:
        user_input = input("User: ")
        if user_input.lower() == "exit":
            break

        messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",  
            messages=messages,
            temperature=0.3
        )

        reply = response.choices[0].message.content
        messages.append({"role": "assistant", "content": reply})

        print(f"chef : {reply}\n")

if __name__ == "__main__":
    chat()