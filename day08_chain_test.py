from studybuddy.loaders import load_all
from studybuddy.chains import summarise_chain

documents = load_all("data")

print("Documents loaded:", len(documents))

print("\n========== STUDY NOTES SUMMARY ==========\n")

summary = summarise_chain(documents)

print(summary)