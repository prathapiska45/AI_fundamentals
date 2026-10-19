from openai import OpenAI
from dotenv import load_dotenv
import os
from tools import TOOLS, function_name_to_function_map
import json

load_dotenv() #by default looks for .env file 

client = OpenAI(
     base_url=os.getenv("BASE_URL"), #ollama server
     api_key=os.getenv("API_KEY")
)

messages=[]
MAX_STEPS=5

messages.append(
     {
           "role":"system",
           "content":"act like a very humble agent."
     }
)

while True:
    user_input=input("\nYou:  ")

    if user_input.lower() in ["exit" , "quit" , "bye" , "goodbye"]:
        break

    messages.append(
            {
                 "role":"user",
                 "content":user_input
            }
        ) 

    for step in range(MAX_STEPS):
        response=client.chat.completions.create(
                    model=os.getenv("MODEL"),
                    messages=messages,
                    tools=TOOLS,
                )
        
        msg=response.choices[0].message

        if not msg.tool_calls:
            break

        messages.append(msg)

        for tool_call in msg.tool_calls:

            func_name=tool_call.function.name
            func_args={}

            try:

              func_args=json.loads(tool_call.function.arguments or "{}")
              fn=function_name_to_function_map[func_name]
              result=fn(**func_args)
            except Exception as e:
                result=f"Error while calling function {func_name} : {e}"

            messages.append(
                {
                      "role" : "tool",
                      "tool_id" : tool_call.id,
                      "content" : str(result)
                }
            )

    else:
        fallback="sorry, i could not finish this within the step limit."  
        messages.append(
            {
                "role" : "assistant",
                "content" : "fallback"
            }
        )

        print("Assistant : " +fallback)
        continue

    
    messages.append(
            {
                "role" : "assistant",
                "content" : msg.content
            }
    )

    print("assistant:" + msg.content)

#response from the llm model :qwen3:4b

#ollama ->JSON ->python object(chat completion)
#hardcoded=>url,key,model name
#assistant takes only once

#role menas what
#.env file is a simple text file that stores key value pairs, = on left,right no space
#user means who is speaking,helps to identify is the speaker
#content =>what they said


