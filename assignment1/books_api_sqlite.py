import sqlite3
import sys
from pathlib import Path

import requests

BOOK_LINK = "https://openlibrary.org/search.json"
BOOK_DB = Path(__file__).with_name("books.db")


def get_books(search_word, book_limit):
    book_params = {
        "q": search_word,
        "limit": book_limit,
        "fields": "title,author_name,first_publish_year",
    }
    book_reply = requests.get(BOOK_LINK, params=book_params, timeout=30)
    book_reply.raise_for_status()
    book_data = book_reply.json()
    return book_data["docs"]


def store_books(book_conn, book_list):
    book_conn.execute(
        """
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            publication_year INTEGER,
            UNIQUE (title, author)
        )
        """
    )

    book_rows = []
    for one_book in book_list:
        book_title = one_book["title"]
        writer_names = one_book.get("author_name")
        if writer_names:
            book_writer = ", ".join(writer_names)
        else:
            book_writer = "Unknown"
        book_year = one_book.get("first_publish_year")
        book_rows.append((book_title, book_writer, book_year))

    book_conn.executemany(
        """
        INSERT INTO books (title, author, publication_year) VALUES (?, ?, ?)
        ON CONFLICT (title, author)
        DO UPDATE SET publication_year = excluded.publication_year
        """,
        book_rows,
    )
    book_conn.commit()


def print_books(book_conn):
    saved_books = book_conn.execute(
        """
        SELECT publication_year, title, author FROM books
        ORDER BY publication_year IS NULL, publication_year, title
        """
    ).fetchall()

    print(f"{len(saved_books)} books in {BOOK_DB.name}\n")
    for book_year, book_title, book_writer in saved_books:
        if not book_year:
            book_year = "----"
        print(f"{book_year}  {book_title} ({book_writer})")


def main():
    try:
        book_list = get_books("python", 10)
    except requests.RequestException as book_error:
        sys.exit(f"Could not fetch books: {book_error}")

    book_conn = sqlite3.connect(BOOK_DB)
    try:
        store_books(book_conn, book_list)
        print_books(book_conn)
    finally:
        book_conn.close()


if __name__ == "__main__":
    main()
