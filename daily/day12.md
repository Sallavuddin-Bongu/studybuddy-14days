# Day 12 – n8n Workflow Automation

## Objective
Learn workflow automation using n8n and connect an AI model to create study points automatically.

## Tools Used
- n8n Cloud
- Wikipedia REST API
- Google Gemini
- Basic LLM Chain
- JSON

## Workflow Built

Manual Trigger → HTTP Request → Edit Fields → Basic LLM Chain

### 1. Manual Trigger
A trigger starts the workflow when I manually click Execute Workflow.

### 2. HTTP Request
Used the Wikipedia REST API to fetch information about Artificial Intelligence.

### 3. Edit Fields
Selected only the required fields:
- title
- extract

Used n8n expressions:
- `{{ $json.title }}`
- `{{ $json.extract }}`

### 4. Basic LLM Chain
Connected Google Gemini as the chat model.

Created a prompt to convert the Wikipedia information into exactly three simple study bullet points for StudyBuddy.

## Concepts Learned

### Trigger
A trigger starts a workflow.

### Node
A node performs one specific task in a workflow.

### JSON Item
JSON is a structured format that stores and transfers data using key-value pairs.

### Expression
An expression dynamically reads data from another node. Example: `{{ $json.title }}`.

## Results
- Successfully created a four-node workflow.
- Retrieved Artificial Intelligence information from Wikipedia.
- Extracted the title and content using Edit Fields.
- Generated three study bullet points using Google Gemini.
- Successfully executed the complete workflow.

## Files
- `n8n/day12-intro-workflow.json`
- `daily/day12.md`

## Conclusion
Today I learned how to build visual AI automation workflows using n8n and connect external APIs with an LLM.

**Day 12 Status: Completed**