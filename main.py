import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
import argparse
from config import system_prompt
from functions.call_function import available_functions, call_function

def main():
    print("Hello from ai-agent!")
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("Api not found")
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    client = genai.Client(api_key=api_key)
    for _ in range(20):
        response = client.models.generate_content(
        model='gemini-2.5-flash', contents=messages,
        config=types.GenerateContentConfig(system_instruction = system_prompt,
        temperature=0, tools=[available_functions]))
        if len(response.candidates) != 0:
            for c in response.candidates:
                messages.append(c.content)
        function_responses = []
        if response.usage_metadata != None:
            if args.verbose:
                print("User prompt:", args.user_prompt)
                print ("Prompt tokens:", response.usage_metadata.prompt_token_count)
                print ("Response tokens:", response.usage_metadata.candidates_token_count)
            if response.function_calls:
                for f in response.function_calls:
                    function_call_result = call_function(f, verbose=args.verbose)
                    if len(function_call_result.parts) == 0:
                        raise Exception (f"Error: content.part is not empty:{function_call_result.parts}" )
                    if function_call_result.parts[0].function_response == None:
                        raise Exception (f"Error: result.parts[0].function_response was none")
                    if function_call_result.parts[0].function_response.response == None:
                        raise Exception (f"Error: function_response.response was None")
                    function_responses.append(function_call_result.parts[0])
                    messages.append(types.Content(role="user", parts=function_responses))
                    if args.verbose:
                        print(f"-> {function_call_result.parts[0].function_response.response}")      
            else:   
                print(response.text)
                break
        else:
            raise RuntimeError("response metadata was empty")
        messages.append(types.Content(role="user", parts=function_responses))
    else: 
        print ("Error: exceeded max iterations with no final answer")
if __name__ == "__main__":
    main()
