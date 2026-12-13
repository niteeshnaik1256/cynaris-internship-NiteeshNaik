from app.llm.ollama_client import generate_response

def main():
    print(" #############################")
    print("      LOCAL AI ASSISTANT      ")
    print(" #############################")

    prompt = input("How Can I Help you?\n")

    response = generate_response(prompt)

    print(response)

if __name__ == "__main__":
    main()