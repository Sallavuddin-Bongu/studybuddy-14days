# Day 13 – StudyBuddy AI Agent (v0.3)

## Objective
Build an AI Agent using n8n that can understand student messages, remember conversation context, and automatically use tools.

## Tools and Technologies
- n8n Cloud
- Google Gemini Chat Model
- AI Agent
- Simple Memory
- Calculator
- Wikipedia

## Workflow Architecture

Chat Trigger → AI Agent

AI Agent connections:
- Google Gemini Chat Model
- Simple Memory (Context Window: 5)
- Calculator Tool
- Wikipedia Tool

## StudyBuddy AI Personality

The AI Agent acts as a friendly learning assistant. It:
- Explains technical topics in simple language.
- Gives concise and accurate answers.
- Uses tools when required.
- Remembers the student's study topic.
- Ends responses with a check-your-understanding question.

## Test Results

### Test 1 – Study Topic
Message: I am studying Data Structures.

Result: StudyBuddy responded successfully.

### Test 2 – Wikipedia
Message: Search Wikipedia for Alan Turing. Give me two important facts about him.

Result: Tested Wikipedia information retrieval.

### Test 3 – Calculator
Message: Calculate 245 * 18 + 120.

Result: Calculator tool executed successfully.

Expected output: **4530**

### Test 4 – Simple Memory
Message: What topic did I tell you I was studying earlier?

Result: StudyBuddy correctly remembered **Data Structures**.

## Key Learnings

1. A Chat Trigger starts a conversation workflow.
2. An AI Agent can choose tools based on a user's request.
3. Simple Memory maintains conversation context.
4. Calculator handles mathematical calculations.
5. Wikipedia helps retrieve factual information.
6. A fixed workflow follows predefined steps, while an AI Agent can choose actions dynamically.

## Day 13 Status

Completed: StudyBuddy AI Agent v0.3 using n8n, Gemini, Simple Memory, Calculator and Wikipedia.