import os
from groq import Groq

# Groq API Key
GROQ_API_KEY = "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"
client = Groq(api_key=GROQ_API_KEY)

try:
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "Test."}],
        max_tokens=10
    )
    print("Bağlantı Başarılı!")
    print(completion.choices[0].message.content)
except Exception as e:
    print(f"Hata oluştu: {e}")
