# Day 3 – Comparing Large, Small, and Local Language Models

## Objective

Compare three language models using the same three prompts. Evaluate their response quality and generation speed.

## Models Tested

| Model | Provider | Model ID |
|---|---|---|
| Groq Large | Groq | `openai/gpt-oss-120b` |
| Groq Small | Groq | `openai/gpt-oss-20b` |
| Ollama Local | Ollama | `qwen2.5:1.5b` |

## Prompts Used

1. Explain Artificial Intelligence in simple words.
2. Explain the difference between AI, Machine Learning and Deep Learning.
3. Give three real-world applications of Generative AI.

## Benchmark Results

| Model | Prompt 1 | Prompt 2 | Prompt 3 | Average Time |
|---|---:|---:|---:|---:|
| Groq Large | 2.80s | 2.08s | 1.40s | **2.09s** |
| Groq Small | 1.59s | 1.59s | 1.41s | **1.53s** |
| Ollama Local | 18.06s | 34.17s | 27.34s | **26.52s** |

## Quality Ratings

| Model | Quality Score |
|---|---:|
| Groq Large | 5/5 |
| Groq Small | 5/5 |
| Ollama Local | 4/5 |

## Observations

- Groq Large provided detailed and well-structured explanations.
- Groq Small provided clear answers and had the fastest average response time.
- Ollama Local successfully generated answers without using a cloud API.
- Ollama Local was significantly slower on my computer.
- All three models successfully answered all three prompts.

## Final Model Selection

**Selected Model: Groq Small (`openai/gpt-oss-20b`)**

Reasons:
- Highest speed in my benchmark.
- Excellent quality rating of 5/5.
- Suitable for testing and developing StudyBuddy.
- Groq provides cloud-based inference through an API.

Ollama remains an alternative when local execution and keeping prompts on the local machine are important.

## Provider Switching

I implemented `get_llm()` in `studybuddy/llm.py` to support two providers:

- `groq`
- `ollama`

The provider can be selected using the `LLM_PROVIDER` variable in the `.env` file.

Example:

```env
LLM_PROVIDER=groq
```

To use the local model:

```env
LLM_PROVIDER=ollama
```

The application can call `get_llm()` without specifying a provider, allowing the environment configuration to select it.

## What I Learned

1. How to install and run a local LLM using Ollama.
2. How to use Groq API with different models.
3. How to measure model response time using Python.
4. How to compare models based on speed and answer quality.
5. How to switch between cloud and local LLM providers.

## Conclusion

Groq Small was the best choice in my three-prompt benchmark because it achieved the fastest average response time while receiving a quality score of 5/5.

This experiment helped me understand the trade-offs between cloud-based and locally running language models.

**Day 3 Completed!**