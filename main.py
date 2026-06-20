from config import AGENTS
from agent import Agent
from report import save_report

from simulation import (
    create_schedule,
    find_meetings,
    run_conversation,
    process_memory_and_relation
)

# Agent 객체 생성
agent_objects = {}

for profile in AGENTS:

    agent = Agent(
        profile["name"],
        profile["age"],
        profile["job"],
        profile["personality"]
    )

    agent_objects[profile["name"]] = agent

# 일정 생성
schedules = {}

for profile in AGENTS:

    schedules[profile["name"]] = create_schedule(
        profile["name"]
    )

# 일정 출력
print("=== SCHEDULE ===")

for name, schedule in schedules.items():

    print(name)

    for time, place in schedule.items():

        print(f"  {time} -> {place}")

print()

# 미팅 찾기
meetings = find_meetings(schedules)

print("=== MEETINGS ===")

for meeting in meetings:

    print(
        f'{meeting["time"]} | '
        f'{meeting["place"]} | '
        f'{", ".join(meeting["people"])}'
    )

# 대화 진행
print("\n=== CONVERSATIONS ===\n")

for meeting in meetings:

    dialogue = run_conversation(meeting)

    print(
        f'[{meeting["time"]}] '
        f'{meeting["place"]}'
    )

    print(dialogue)
    print()

    process_memory_and_relation(
        meeting,
        dialogue,
        agent_objects
    )

# 리포트 저장
save_report(
    list(agent_objects.values())
)

print("\nreport.txt 생성 완료")