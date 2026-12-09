# first llm is file we created and second llm_1 is variable we have written in same file

from llm import llm_1

messages=[
    {
        "role":"system",
        "content":"Heyy,How can I help you!"
    }
]
while True:

    user_input=input("\n Ask here: ")

    if user_input.lower()=="stop":
        break
    messages.append(
        {
            "role":"user",
            "content":user_input
        }
    )

    response=llm_1.invoke(messages)
    messages.append(
        {
            "role":"assistant",
            "content":response.content
       }
    )
    print("\nGot it: ",response.content)