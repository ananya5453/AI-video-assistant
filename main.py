from dotenv import load_dotenv
from core.rag_engine import ask_question, build_rag_chain
from utlis.audio_processor import process_input
from core.transcriber import transcribe_all
from core.summarize import summarize, generate_title
from core.extractor import extract_action_items, extract_key_decisions, extract_questions

load_dotenv()

def run_pipeline(source:str, language : str = "english"):
   print("starting AI video Assistant")

   chunks = process_input(source)

   transcript = transcribe_all(chunks, language = language)
   print("raw transcription (first 300 characters ) {transcript[:300]}")

   title = generate_title(transcript)

   summary = summarize(transcript)

   action_items = extract_action_items(transcript)

   decisions = extract_key_decisions(transcript) 
   questions = extract_questions(transcript)

   rag_chain = build_rag_chain(transcript)

   return{
      "title" : title,
      "transcript" : transcript,
      "summary" : summary,
      "action_items" : action_items,
      "key_decisions" : decisions,
      "open_questions": questions,
      "rag_chain": rag_chain,
   }

if __name__ == "__main__":
   source = input("enter youtube URL or local file path:").strip()
   language = input("language (english/hinglish): ").strip() or "english"
   result = run_pipeline(source, language)

   print("\n" + "=" * 60)
   print(f" Title: {result['title']}")
   print(f"\n summary:\n{result['summary']}")
   print(f"\n Action Items:\n{result['action_items']}")
   print(f"\n Key decisions:\n{result['key_decisions']}")
   print(f"\n open questions:\n{result['open_questions']}")
   print("=" * 60)

   print("\n chat with your meeting (type 'exit' to quit)\n")
   rag_chain = result["rag_chain"]
   while True:
      question = input("you: ").strip()
      if question.lower() in ["exit", "quit", "q"]:
         print("goodbye!")
         break
      if not question:
         continue
      answer = ask_question(rag_chain, question)
      print(f"\n Assistant: {answer}\n")




