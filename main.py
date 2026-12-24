
import time

from studybuddy.chains import study_chain

topics = [
    {
        "topic": "Neural Networks",
        "level": "college"
    },
    {
        "topic": "Operating Systems",
        "level": "college"
    },
    {
        "topic": "Database Management Systems",
        "level": "college"
    }
]

print("\nWaiting 30 seconds for Groq rate limit...")
time.sleep(30)

print("\n========== STUDY CHAIN ==========\n")

results = study_chain.batch(
    topics,
    config={"max_concurrency": 1}
)

for result in results:
    print("TOPIC:", result["topic"])

    print("\nEXPLANATION:")
    print(result["explanation"])

    print("\nTHREE REVISION POINTS:")
    print(result["revision_points"])

    print("=" * 60)
