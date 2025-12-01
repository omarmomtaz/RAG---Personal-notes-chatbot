# pip install transformers torch

from transformers import pipeline

print("Loading AI model... (first time takes a minute)")

# Load a text generation model from Hugging Face
generator = pipeline("text-generation", model="distilgpt2")

# Your own notes!
notes = [
    "Python is a high-level programming language known for its simplicity and readability. It's great for beginners.",
    "Machine learning is a subset of AI that focuses on learning from data without explicit programming.",
    "Django is a popular web framework for Python used to build web applications quickly.",
    "Neural networks are computational models inspired by biological neurons in the human brain.",
    "Git is a version control system used by developers to track changes in code and collaborate."
]

def find_relevant_notes(question, notes):
    """Find notes that contain keywords from the question"""
    relevant = []
    keywords = question.lower().split()
    
    for note in notes:
        # Check keywords if appears in the note
        if any(keyword in note.lower() for keyword in keywords):
            relevant.append(note)
    
    return relevant

def ask_question(question):
    """RAG: Retrieve relevant notes and Generate answer"""
    
    print(f"\n{'='*60}")
    print(f"QUESTION: {question}")
    print(f"{'='*60}")
    
    # STEP 1: RETRIEVE relevant notes
    relevant_notes = find_relevant_notes(question, notes)
    
    if not relevant_notes:
        print("\n❌ No relevant notes found in knowledge base.")
        return
    
    print(f"\n📚 Retrieved {len(relevant_notes)} relevant note(s):")
    for i, note in enumerate(relevant_notes, 1):
        print(f"  {i}. {note}")
    
    # STEP 2: GENERATE answer using retrieved context
    prompt = f"""Based on these notes:
{chr(10).join(f'- {note}' for note in relevant_notes)}

Question: {question}

Answer:"""
    
    print(f"\n🤖 Generating answer...")
    response = generator(prompt, max_length=150, num_return_sequences=1, 
                        temperature=0.7, do_sample=True)
    
    answer = response[0]['generated_text'].replace(prompt, "").strip()
    
    print(f"\n{'='*60}")
    print(f"ANSWER:")
    print(f"{'='*60}")
    print(answer)
    print(f"{'='*60}\n")

# Example questions
print("\n" + "="*60)
print("RAG CHATBOT - Ask questions about your notes!")
print("="*60)

# Try questions
questions = [
    "What is Python?",
    "Tell me about machine learning",
    "What is Git used for?"
]

print("\nTrying example questions:\n")
for question in questions:
    ask_question(question)
    print("\n" + "-"*60 + "\n")

#------------------------------------------------------------------------------------------------------
# Interactive mode
print("\n💬 Now try your own questions!")
print("(Type 'quit' to exit)\n")

while True:
    user_question = input("Your question: ").strip()
    if user_question.lower() in ['quit', 'exit', 'q']:
        print("Goodbye! 👋")
        break
    if user_question:
        ask_question(user_question)