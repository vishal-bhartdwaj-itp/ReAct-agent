from agent.react_agent import ReActAgent


if __name__ == "__main__":

    agent = ReActAgent()

    while True:
        query = input("\nAsk Anything: ")

        if query.lower() == "exit":
            break

        answer = agent.run(query)

        print("\nFinal Answer:")
        print(answer)