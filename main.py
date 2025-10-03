from my_agent.agent import agent


def main():
    print("🤖 Local Agent Ready! Type 'quit' to exit.")
    while True:
        user_input = input("Ask me anything: ")
        if user_input.lower() in ["quit", "exit"]:
            break
        answer = agent(user_input)
        print(answer)


if __name__ == "__main__":
    main()
