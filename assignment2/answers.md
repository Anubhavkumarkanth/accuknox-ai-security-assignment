# Assignment 2

## 1. My rating

A = can code independently, B = can code under supervision, C = little or no understanding

| Area | Rating |
|---|---|
| LLM | A |
| Deep Learning | B |
| AI | B |
| ML | B |

## 2. Key components of an LLM chatbot

To create a chatbot using an LLM, I would need the following main components:

1. Frontend: This is the chat page where users type their messages.

2. Backend: This consists of the code that processes the message and communicates with the LLM. The API key is kept here, not on the frontend page.

3. Prompt: This includes the instructions for the LLM, specifying what it should respond to and what it should not.

4. Chat history: The LLM does not retain previous messages on its own, so I must resend them along with the new message.

5. Data: This refers to the documents or database the bot might need to reference when providing answers based on my data.

6. LLM: This is the model responsible for generating replies, such as Gemini.

Here's how it functions: The user enters a message, which the frontend sends to the backend. The backend incorporates the prompt, previous messages, and any necessary data, forwarding everything to the LLM. The LLM then generates a reply, which the backend verifies before the user sees it on the page. The process of finding the appropriate data beforehand and supplying it to the LLM is referred to as RAG.

I built a simplified version in UPI Pulse. In this setup, the page forwards the question to a FastAPI backend, where Gemini constructs an SQL query, and my code validates the query before execution. However, it does not manage chat history, meaning each question is treated individually.

One issue I encountered was prompt injection. A document that the bot processes may contain a hidden harmful instruction, and no filter can catch everything. Therefore, I would restrict the bot's access.

In UPI Pulse, I faced another challenge. The bot answered two questions it should have declined. While the numbers provided were accurate, they did not correctly address the questions asked.

## 3. Vector databases

A vector database stores information in the form of vectors, which are essentially lists of numbers. An embedding model transforms text into these numerical representations. When two texts convey similar meanings, their corresponding numbers are generally close to each other.

This characteristic makes vector databases particularly useful for searching by meaning rather than relying solely on exact words. For instance, searching for "payment failed" could also yield results for "transaction was declined." However, if I require an exact match, such as all records for HDFC Bank, a traditional database would serve better.

To utilize a vector database, I would break documents into smaller segments, convert each segment into a vector, and store them accordingly. When a question arises, I would also convert that question into a vector, prompting the database to return the most relevant parts.

The issue I have chosen to address with this setup is that UPI Pulse indicates which bank experienced the most failed payments within a month, but it cannot explain the reasons behind it since the data consists only of numbers. When I inquired as to why one bank's failures increased, it simply presented the monthly figures. Therefore, I plan to save public notices from banks and NPCI regarding outages and maintenance and enable the bot to search through these for explanations.

I would select Chroma for the following reasons:

- It is free and open source.
- It operates within Python, eliminating the need for a separate server, which is advantageous since my project already uses Python.
- I can associate each notice with the corresponding bank and month, allowing me to filter effectively and avoid retrieving notices from incorrect months.
- Given that my dataset would be relatively small, a large system is unnecessary.

Should the data grow significantly, I would then consider a solution like Qdrant.

I have yet to use any vector databases, so my initial step would be to test it with a handful of notices.