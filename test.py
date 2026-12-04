from dotenv import load_dotenv
load_dotenv()
from utlis.audio_processor import process_input
from core.transcriber import transcribe_all
from core.summarize import summarize, generate_title
from core.extractor import extract_action_items, extract_key_decisions, extract_questions
import os

source = "https://youtu.be/m-bT5v5Tm7w?si=Hg40a0KMc3mjLrPA"
language = "english" 

chunks = process_input(source)
transcript = transcribe_all(chunks, language=language)
print("\n" + "=" *60)
print(" TRANSCRIPT ")
print("=" * 60)
print(transcript[:500] + "..." if len(transcript) > 500 else transcript)

title = generate_title(transcript)
summary = summarize(transcript)

print("\n" + "=" *60)
print(f"Title: {title}")
print("=" * 60)
print("\n SUMMARY")
print("=" * 60)
print(summary)

action_items = extract_action_items(transcript)
decisions = extract_key_decisions(transcript)
questions = extract_questions(transcript)

print("\n" + "=" * 60)
print("ACTION ITEMS")
print("=" * 60)
print(action_items)

print("\n" + "=" * 60)
print("KEY DECISIONS")
print("=" * 60)
print(decisions)

print("\n" + "=" * 60)
print(" OPEN QUESTIONS")
print("=" * 60)
print(questions)
