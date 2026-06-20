# Week 5 Multi-Agent Simulation

글로벌 프로젝트 하계 과정 5주차 과제입니다.

여러 Agent가 가상의 프로젝트 팀원으로 활동하며, 시간대별 장소 계획을 수립하고 같은 장소에 있는 Agent끼리 자동으로 대화합니다. 대화 후에는 Fact를 Memory에 저장하고, 상대방에 대한 Reflection을 Relation Map에 기록합니다. 시뮬레이션 종료 후 특정 Agent 관점의 리포트를 생성합니다.

---

## 프로젝트 주제

### Maply 프로젝트 팀 협업 시뮬레이션

Maply 프로젝트를 진행하는 팀원들이 하루 동안 여러 장소를 이동하며 대화하고 협업하는 상황을 가정했습니다.

각 Agent는 다음 정보를 가지고 있습니다.

* 이름(Name)
* 나이(Age)
* 직업(Job)
* 성격(Personality)

Agent들은 대화를 통해 서로에 대한 정보를 학습하고 관계를 형성합니다.

---

## 구현 기능

### Agent

* 이름, 나이, 직업, 성격 정보 보유
* Memory 저장 기능
* Relation Map 저장 기능

### Planning

* 시간대별 활동 계획 생성
* 장소 이동 시뮬레이션

시간대 예시

* 09:00
* 13:00
* 17:00
* 20:00

장소 예시

* Home
* School
* Cafe
* Meeting Room

### Conversation

* 같은 장소에 있는 Agent 자동 매칭
* OpenAI API를 활용한 대화 생성
* Maply 프로젝트 관련 대화 진행

### Memory

대화 종료 후 LLM을 이용하여 Fact를 추출합니다.

예시

* 데이터 시각화 작업이 거의 완료되었다.
* 다음 주 베타 테스트를 시작할 예정이다.

추출된 Fact는 참여 Agent의 Memory에 저장됩니다.

### Reflection

대화 종료 후 Agent가 상대방에 대해 느낀 인상을 생성합니다.

예시

* 책임감 있는 팀원이다.
* 프로젝트를 체계적으로 진행한다.

Reflection은 Relation Map에 저장됩니다.

### Report

시뮬레이션 종료 후 report.txt 파일을 생성합니다.

포함 내용

* Agent별 Memory
* Agent별 Relation

---

## 실행 방법

### 1. 가상환경 생성

```bash
python -m venv venv
source venv/bin/activate
```

### 2. 패키지 설치

```bash
pip install -r requirements.txt
```

### 3. OpenAI API Key 설정

프로젝트 루트에 .env 파일 생성

```env
OPENAI_API_KEY=your_api_key
```

### 4. 실행

```bash
python main.py
```

실행 후

* 일정 생성
* Agent 자동 대화
* Fact 추출
* Reflection 생성
* report.txt 저장

이 자동으로 수행됩니다.

---

## 프로젝트 구조

```text
web-programming-week5
│
├── agent.py
├── config.py
├── llm.py
├── main.py
├── report.py
├── simulation.py
├── requirements.txt
├── report.txt
└── README.md
```

---

## 구현 결과

* Agent 생성
* Memory 저장
* Relation Map 저장
* 자동 일정 계획
* 장소 기반 대화 생성
* Fact Extraction
* Reflection Generation
* Report 생성

