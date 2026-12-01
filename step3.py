import json
from google import genai
from google.genai import types

client = genai.Client(api_key=os.environ("GEMINI_API_KEY"))

def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

read_file_declaration = {
    "name": "read_file",
    "description": "read a text file and return its content.",
    "parameters": {
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "Path of the file to read"},
        },
        "required": ["path"],
    },
}

tools = types.Tool(function_declarations=[
    types.FunctionDeclaration(**read_file_declaration)
    ])
config = types.GenerateContentConfig(tools=[tools])

chat = client.chats.create(model="gemini-3.6-flash", config=config)

response = chat.send_message("What is inside notes.txt? Summarize it in one line.")

while True:
    part = response.candidates[0].content.parts[0]

    # Kalau tidak ada function_call, berarti sudah selesai dan kaasih jawaban normal
    if not part.function_call:
        print(response.text)
        break
    fn_call = part.function_call
    args = dict(fn_call.args)
    print(f"model wants to run: read_file({args})")

    result = read_file(**args)

    function_response_part = types.Part.from_function_response(
        name=fn_call.name,
        response={"result": result}
    )
    response = chat.send_message(function_response_part)
