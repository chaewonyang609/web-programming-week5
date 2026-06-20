import random
from config import TIME_SLOTS, PLACES

from llm import (
    generate_dialogue,
    extract_fact,
    generate_reflection
)

def create_schedule(agent_name):

    schedule = {}

    for time in TIME_SLOTS:
        schedule[time] = random.choice(PLACES)

    return schedule


def find_meetings(schedules):

    meetings = []

    for time in TIME_SLOTS:

        place_map = {}

        for agent_name, schedule in schedules.items():

            place = schedule[time]

            if place not in place_map:
                place_map[place] = []

            place_map[place].append(agent_name)

        for place, people in place_map.items():

            if len(people) >= 2 and place != "Home":

                meetings.append(
                    {
                        "time": time,
                        "place": place,
                        "people": people
                    }
                )
    return meetings

def run_conversation(meeting):

    people = meeting["people"]

    if len(people) < 2:
        return None

    return generate_dialogue(
        people[0],
        people[1]
    )

def process_memory_and_relation(meeting, dialogue, agent_objects):

    people = meeting["people"]

    fact = extract_fact(dialogue)

    for person in people:

        agent_objects[person].add_memory(
            fact
        )

    for person in people:

        for other in people:

            if person != other:

                reflection = generate_reflection(
                    person,
                    other,
                    dialogue
                )

                agent_objects[
                    person
                ].update_relation(
                    other,
                    reflection
                )