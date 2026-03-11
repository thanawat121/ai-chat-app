import ollama

while True:
    user = input("You: ")

    response = ollama.chat(
        model='llama3',
        messages=[{'role': 'user', 'content': user}]
    )

    print("AI:", response['message']['content'])