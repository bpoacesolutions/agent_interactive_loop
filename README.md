# Interactive AI Agent Loop

## Overview

This example extends the agent pipeline into an interactive loop, allowing continuous conversation with a language model.

The system processes user input, retrieves relevant memory, generates a response, and repeats the process.

---

## Architecture

Each interaction follows this sequence:

```text
User input
↓
Retrieve relevant memory (embeddings + similarity)
↓
Inject context into prompt
↓
Send prompt to language model
↓
Generate response
```

This loop repeats for each user message.

---

## Interaction Loop

Instead of processing a single query, the system continuously listens for user input:

```text
while True:
    user_input → process → response
```

This creates a conversational interface.

---

## Memory Retrieval

The agent retrieves the most relevant memory entries for each query using semantic similarity.

This ensures that responses remain contextually relevant.

---

## Language Model

The system uses:

* Ollama

Model:

* Llama 3

---

## Installation

```bash
pip install sentence-transformers scikit-learn requests
```

Run the model:

```bash
ollama pull llama3
```

---

## Running the Example

```bash
python main.py
```

Type messages in the terminal to interact with the agent.

To exit:

```text
exit
```

---

## Limitations

* memory is static
* conversation history is not stored
* responses are independent between turns

---

## Applications

* conversational interfaces
* chatbot systems
* command-line AI assistants

---

## References

* Ollama
* sentence-transformers
* scikit-learn
