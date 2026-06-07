"""Summative Lab: Analyze a News Article.

This script provides reusable text-analysis functions and a small command-line
program for analyzing a news article text file.
"""

import re
from collections import Counter
from pathlib import Path


ARTICLE_FILENAMES = [
    "News Article for Python AssessmentL.txt",
    "News Article for Python AssessmentL",
    "News Article for Python Assessment.txt",
    "News Article for Python Assessment",
    "news_article.txt",
    "newsArticle.txt",
    "article.txt",
    "Summative Lab: Analyze a News Article",
]

SAMPLE_ARTICLE = """Artificial intelligence is changing how people work with information.
Natural language processing tools can summarize articles, detect patterns, and
help teams understand large amounts of text more quickly.

For technology startups, these tools create new opportunities. Teams can use
text analysis to count important words, measure writing style, and identify the
main ideas in a news article."""


def get_words(text):
    """Return a list of lowercase words with punctuation excluded."""
    return re.findall(r"[A-Za-z0-9]+(?:['-][A-Za-z0-9]+)*", text.lower())


def count_specific_word(text, search_word):
    """Count how many times search_word appears as a whole word in text."""
    if not text or not search_word:
        return 0

    pattern = r"\b" + re.escape(search_word.lower()) + r"\b"
    matches = re.findall(pattern, text.lower())
    return len(matches)


def identify_most_common_word(text):
    """Return the most common word in text, or None for an empty string."""
    words = get_words(text)

    if not words:
        return None

    word_counts = Counter()
    for word in words:
        word_counts[word] += 1

    return word_counts.most_common(1)[0][0]


def calculate_average_word_length(text):
    """Calculate the average word length after removing punctuation."""
    words = get_words(text)

    if not words:
        return 0.0

    total_length = 0
    for word in words:
        cleaned_word = re.sub(r"[^A-Za-z0-9]", "", word)
        total_length += len(cleaned_word)

    return total_length / len(words)


def count_paragraphs(text):
    """Count paragraphs separated by one or more empty lines."""
    if not text or not text.strip():
        return 1

    paragraphs = re.split(r"\n\s*\n", text.strip())
    return len([paragraph for paragraph in paragraphs if paragraph.strip()])


def count_sentences(text):
    """Count sentences using periods, exclamation marks, and question marks."""
    if not text or not text.strip():
        return 1

    sentence_endings = re.findall(r"[.!?]+", text)

    if sentence_endings:
        return len(sentence_endings)
    else:
        return 1


def read_article_text():
    """Read article text from a known filename, or return sample text."""
    current_folder = Path(__file__).resolve().parent

    for filename in ARTICLE_FILENAMES:
        article_path = current_folder / filename
        if article_path.exists() and article_path.read_text(encoding="utf-8").strip():
            return article_path.read_text(encoding="utf-8")

    return SAMPLE_ARTICLE


def display_analysis(article_text, search_word):
    """Print all required analysis results."""
    print("News Article Text Analysis")
    print("--------------------------")
    print(f"Specific word searched: {search_word}")
    print(f"Specific word count: {count_specific_word(article_text, search_word)}")
    print(f"Most common word: {identify_most_common_word(article_text)}")
    print(
        "Average word length: "
        f"{calculate_average_word_length(article_text):.2f}"
    )
    print(f"Number of paragraphs: {count_paragraphs(article_text)}")
    print(f"Number of sentences: {count_sentences(article_text)}")


def main():
    """Run the article analyzer from the command line."""
    article_text = read_article_text()
    keep_running = "yes"

    while keep_running == "yes":
        try:
            search_word = input("Enter the word you want to count: ").strip()
        except EOFError:
            search_word = "the"
            keep_running = "no"

        if search_word:
            display_analysis(article_text, search_word)
        else:
            print("No word entered. Please try again.")

        if keep_running == "yes":
            try:
                answer = input("Would you like to search another word? yes/no: ")
                keep_running = answer.strip().lower()
            except EOFError:
                keep_running = "no"

            if keep_running != "yes":
                print("Text analysis complete.")
            else:
                print()


if __name__ == "__main__":
    main()
