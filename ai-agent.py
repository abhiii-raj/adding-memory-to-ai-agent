from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

messages = []


while True:
    #taking user input
    user_input = input("\nYou: ")

    #condition to break from the loop
    if user_input.lower() in ["bye", "exit", "quit"]:
        break

    # giving user_input to the model
    messages.append(
        {
            "role":"user",
            "content": user_input
        }
    )

    #taking the response back into response
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )

    #giving the context to the model (baad mein linko ya pehle likho sab barabar hai)
    messages.append(
        {
            "role":"assistant",
            "content": response.choices[0].message.content
        }
    )
    
    #retrieving the response
    print("Assistant: ", response.choices[0].message.content)


