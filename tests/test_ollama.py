import ollama

print("Connecting to Ollama...")

response = ollama.chat(
    model="llama3",
    messages=[{"role": "user", "content": "Hello"}]
)

print("Response received:")
print(response)
print(response["message"]["content"])
