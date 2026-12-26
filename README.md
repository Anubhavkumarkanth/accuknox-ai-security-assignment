# AccuKnox AI Security Engineer Trainee Assignment

Here is my submission for the AccuKnox AI Security Engineer Trainee assessment.

Within this repository you'll find my Python and SQLite work, my replies to the questions regarding LLM chatbots and vector databases, along with an explanation of my UPI Pulse project.

## Repository contents

- The Python scripts, example datasets, and SQLite exercises are in "assignment1".

- My written responses regarding LLMs, chatbot system design, and vector databases can be found in "assignment2".

- Details about the UPI Pulse and why it was challenging are in "assignment3".

- "AccuKnox_Assignment.pdf" contains the complete written assignment.

## Assignment 1

The first assignment contains three tasks:

1. Obtaining book data through the Open Library API and loading it into a SQLite database.

2. Pulling student results data from an API, computing the mean score, and visualising the data as a bar chart.

3. Importing users from a CSV file and adding those users, if valid, to a SQLite database.

Since there is no API for the student-score problem, I created a simple local API with "student_api. Py".

## Running the scripts

Install the required packages:

```bash

pip install -r assignment1/requirements. Txt

```

Run the books API and SQLite task:

```bash

python assignment1/books_api_sqlite. Py

```

Run the CSV to SQLite task:

```bash

python assignment1/csv_to_sqlite. Py

```

To attempt the student-score task, run the local API in one terminal:

```bash

python assignment1/student_api. Py

```

Now, in a second terminal, execute the chart script:

```bash

python assignment1/student_scores_chart. Py

```

The chart is saved as:

```text

assignment1/scores. Png

```

## Assignment 2

This section contains my answers about:

- Ratings I've received in LLM, Deep Learning, AI, and ML up to now.

- The core elements that form an LLM chatbot.

- RAG, chat history, tools, prompts, and output sanitization.

- Prompt injection and limiting model permissions.

- Vector databases and similarity search.

- I am opting for Chroma for this small scale document retrieval use case.

As I've not yet employed a vector database in a production environment, my initial trial will be on a limited scale of documents.

## Assignment 3

My most satisfying piece of work is probably UPI Pulse.

UPI Pulse visualizes the failure of UPI transactions at 50 of India's top banks each month using data from NPCI. It also provides a natural language interface for users to query this dataset.

## Project links

- [UPI Pulse live site](https://anubhavkumarkanth.github.io/upi-pulse/)

- [UPI Pulse source code](https://github.com/Anubhavkumarkanth/upi-pulse)

- [Most complex Python code](https://github.com/Anubhavkumarkanth/upi-pulse/blob/main/pipeline/ask. Py)

- [Most complex database code](https://github.com/Anubhavkumarkanth/retail-cancellation-leakage/blob/main/sql/03_metrics. Sql)

Additionally, I've documented assumptions, constraints and tests that I've performed in the context of this exercise.
