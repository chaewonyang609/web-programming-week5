def save_report(agents):

    with open("report.txt", "w", encoding="utf-8") as f:

        for agent in agents:

            f.write(f"=== {agent.name} ===\n\n")

            f.write("MEMORY\n")

            for memory in agent.memory:
                f.write(f"- {memory}\n")

            f.write("\nRELATIONS\n")

            for person, relation in agent.relations.items():
                f.write(
                    f"- {person}: {relation}\n"
                )

            f.write("\n\n")