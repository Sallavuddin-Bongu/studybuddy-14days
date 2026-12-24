# Day 4 – Building LLM Chains

## Objective
Built two LangChain workflows to explain academic topics and generate revision points.

## Chains Created

### 1. Explain Chain
- Accepts a topic and learning level.
- Generates a structured explanation.
- Supports school, college, and professional levels.

### 2. Study Chain
- First, explains the given topic.
- Then, converts the explanation into exactly three revision points.
- Uses a two-step workflow.

## Topics Tested
1. Neural Networks
2. Operating Systems
3. Database Management Systems

## Key Learning
- Learned to use `ChatPromptTemplate`.
- Learned to connect components using the `|` operator.
- Learned to use `RunnableLambda` and `RunnablePassthrough`.
- Used `.batch()` to process multiple topics.
- Learned how to manage API rate limits.

## Workflow vs Agent

A workflow follows predefined steps, whereas an agent can decide which actions and tools to use based on the task.

## Result
Successfully generated explanations and three revision points for all three topics using the StudyBuddy study chain.