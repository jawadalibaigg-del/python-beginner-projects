"""
Text Analyzer - a beginner Python project.

Type or paste any text (or load it from a file) and this program tells you
useful facts about it: how many words and characters it has, how many
sentences and paragraphs, the average word length, the most common words,
the longest word, and roughly how long it takes to read.

Concepts used: strings, lists, dictionaries, collections.Counter, functions,
loops, file reading, and basic error handling with try/except.
"""

import re
import string
from collections import Counter


def clean_word(word):
    """Remove punctuation from the start and end of a word and make it lowercase."""
    return word.strip(string.punctuation).lower()


def split_words(text):
    """Split text into a list of clean words (no punctuation, all lowercase)."""
    raw_words = text.split()
    words = [clean_word(word) for word in raw_words]
    # Drop empty strings that appear when a "word" was only punctuation.
    return [word for word in words if word]


def count_sentences(text):
    """Count sentences by counting sentence-ending marks (. ! ?)."""
    marks = re.findall(r"[.!?]+", text)
    return len(marks)


def count_paragraphs(text):
    """Count paragraphs: blocks of text separated by blank lines."""
    blocks = [block for block in text.split("\n\n") if block.strip()]
    return len(blocks)


def analyze_text(text):
    """Analyze one piece of text and return all the results in a dictionary."""
    words = split_words(text)
    word_count = len(words)
    unique_words = len(set(words))
    char_count = len(text)
    char_no_spaces = len(text.replace(" ", "").replace("\n", ""))
    sentence_count = count_sentences(text)
    paragraph_count = count_paragraphs(text)

    if word_count > 0:
        total_letters = sum(len(word) for word in words)
        avg_word_length = total_letters / word_count
        longest_word = max(words, key=len)
        # Counter counts how many times each word appears.
        most_common = Counter(words).most_common(5)
        # Average reading speed is about 200 words per minute.
        reading_minutes = word_count / 200
    else:
        avg_word_length = 0
        longest_word = ""
        most_common = []
        reading_minutes = 0

    return {
        "words": word_count,
        "unique_words": unique_words,
        "characters": char_count,
        "characters_no_spaces": char_no_spaces,
        "sentences": sentence_count,
        "paragraphs": paragraph_count,
        "avg_word_length": round(avg_word_length, 2),
        "longest_word": longest_word,
        "most_common": most_common,
        "reading_minutes": round(reading_minutes, 2),
    }


def print_report(results):
    """Print the analysis results in a neat, readable report."""
    print("\n========== TEXT ANALYSIS REPORT ==========")
    print(f"Words:               {results['words']}")
    print(f"Unique words:        {results['unique_words']}")
    print(f"Characters:          {results['characters']}")
    print(f"Characters (no spaces): {results['characters_no_spaces']}")
    print(f"Sentences:           {results['sentences']}")
    print(f"Paragraphs:          {results['paragraphs']}")
    print(f"Average word length: {results['avg_word_length']} letters")
    print(f"Longest word:        {results['longest_word']}")
    print(f"Reading time:        about {results['reading_minutes']} minute(s)")
    print("\nTop 5 most common words:")
    if results["most_common"]:
        for word, count in results["most_common"]:
            print(f"  {word}: {count} time(s)")
    else:
        print("  (no words found)")
    print("==========================================\n")


def load_text_from_file():
    """Ask the user for a file name and return its text, or None if it fails."""
    filename = input("Enter the file name (for example sample.txt): ").strip()
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: the file '{filename}' was not found.")
    except OSError as error:
        print(f"Error: could not read the file. {error}")
    return None


def type_text():
    """Let the user type or paste text, finishing with an empty line."""
    print("Type or paste your text below.")
    print("Press Enter on an empty line to finish.\n")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    return "\n".join(lines)


def show_menu():
    """Show the main menu and return the user's choice."""
    print("========== TEXT ANALYZER ==========")
    print("1. Type or paste text")
    print("2. Analyze a text file")
    print("3. Analyze the built-in sample text")
    print("4. Quit")
    return input("Choose an option (1-4): ").strip()


SAMPLE_TEXT = (
    "Python is a simple and powerful programming language. "
    "Many beginners start with Python because it is easy to read and write. "
    "With Python, you can build games, websites, and machine learning models. "
    "Practice every day, and Python will become easy for you!"
)


def main():
    """Run the menu loop until the user chooses to quit."""
    while True:
        choice = show_menu()

        if choice == "1":
            text = type_text()
        elif choice == "2":
            text = load_text_from_file()
            if text is None:
                continue
        elif choice == "3":
            text = SAMPLE_TEXT
            print("\nAnalyzing the built-in sample text...")
        elif choice == "4":
            print("Goodbye! Keep practicing Python.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3 or 4.\n")
            continue

        if not text.strip():
            print("The text is empty. Nothing to analyze.\n")
            continue

        results = analyze_text(text)
        print_report(results)


if __name__ == "__main__":
    main()
