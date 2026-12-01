from google import genai

client = genai.Client(api_key=os.environ("GEMINI_API_KEY"))

response = client.models.generate_content(
    model ="gemini-3.6-flash",
    contents = "Apa itu bhineka tunggal ika?"
)

print(response.text)

chat = client.chats.create(model="gemini-3.6-flash")

while True:
    user_input = input("You:")
    if user_input.strip() .lower() in ("exit", "quit"):
        break

    response = chat.send_message(user_input)
    reply = response.text
    print("Bot:", reply)