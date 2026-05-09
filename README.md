# RAG Chatbot – Personal Notes Q&A

A lightweight Retrieval-Augmented Generation (RAG) chatbot that answers questions based on your own notes. It uses keyword matching to retrieve relevant notes and a Hugging Face text generation model (`distilgpt2`) to generate answers.

## Features

- **Retrieval** – Keyword‑based retrieval from a hardcoded set of personal notes.
- **Generation** – Uses the `distilgpt2` text generation model to produce answers grounded in the retrieved context.
- **Interactive & Batch Mode** – Try built‑in example questions or type your own queries.
- **Fully Local** – No external API calls; runs entirely on your machine after model download.

## Requirements

- Python 3.8+
- `transformers`, `torch`

Install with:

```bash
pip install transformers torch
```

The `distilgpt2` model (~320 MB) will be downloaded automatically on first run.

## Installation

1. Clone the repository or download `main.py`.
2. Install the dependencies (see above).
3. Run the script.

## Usage

Run the chatbot:

```bash
python main.py
```

The script will:
1. Load the `distilgpt2` model (downloading it if needed).
2. Answer three built‑in example questions using the default notes.
3. Enter interactive mode – type your own questions.
4. Type `quit`, `exit`, or `q` to leave.

### Customise the knowledge base

Edit the `notes` list inside `main.py` to add your own study notes, documentation snippets, or FAQs.

## How It Works

1. **Retrieve** – The question is split into keywords. Any note that contains at least one keyword is considered relevant.
2. **Generate** – The relevant notes are injected into a prompt, and `distilgpt2` generates an answer based on that context.
3. The generated answer is printed after stripping the prompt.

## Example Output

```
======================================================================
RAG CHATBOT - Ask questions about your notes!
======================================================================

Trying example questions:

======================================================================
QUESTION: What is Python?
======================================================================

📚 Retrieved 1 relevant note(s):
  1. Python is a high-level programming language known for its simplicity and readability. It's great for beginners.

🤖 Generating answer...

======================================================================
ANSWER:
======================================================================
Python is a high-level programming language that is easy to learn and use. It is used for a wide range of tasks, including web development, data analysis, artificial intelligence, and more.
======================================================================
...
💬 Now try your own questions!
(Type 'quit' to exit)

Your question:
```

## File Structure

```
.
├── main.py        # Complete RAG chatbot script
└── README.md      # This file
```

## Customisation

- **Change the model** – Replace `"distilgpt2"` with any Hugging Face causal language model (e.g., `"gpt2"`, `"EleutherAI/gpt-neo-125M"`, `"facebook/opt-125m"`).
- **Improve retrieval** – Replace the keyword‑based retrieval with embeddings and vector similarity (e.g., using `sentence-transformers`) for better relevance.
- **Adjust generation parameters** – Modify `max_length`, `temperature`, `top_k`, etc., in the `generator()` call.

## Troubleshooting

- **Model download hangs** – Verify your internet connection; the model file is about 320 MB.
- **Out of memory** – `distilgpt2` is relatively lightweight, but if you run out of RAM, try a smaller model like `"sshleifer/tiny-gpt2"` or use CPU offloading.
- **No relevant notes found** – The keyword matching is basic. Expand your notes or rephrase your question to include keywords present in the notes.

## Contributing

Issues and pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## License

This project is licensed under the MIT License – see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Hugging Face for the Transformers library and `distilgpt2` model.
- The RAG concept from Facebook AI Research.
