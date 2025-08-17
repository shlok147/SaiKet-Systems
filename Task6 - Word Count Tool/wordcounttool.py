import os
import time
import sys

def time_delay():
    """A small delay for better user experience."""
    time.sleep(0.5)

def main():
    """Main function to start the program and handle user input."""
    while True:
        file_name = input("Enter file name (e.g., mytext.txt): ").strip()
        if not file_name.endswith(".txt"):
            file_name += ".txt"

        if os.path.exists(file_name):
            print("File is present. Opening it...\n")
            time_delay()
            process_file(file_name)
            break
        else:
            print("File is not found. Please try again.\n")
            time_delay()

def process_file(file_name):
    """Opens and processes the file to count words, characters, and lines."""
    num_words = 0
    num_chars = 0
    num_lines = 0
    word_counts = {}

    try:
        with open(file_name, "r") as f:
            print("File opened. Getting data...\n")
            time_delay()
            for line in f:
                num_lines += 1
                num_chars += len(line)
                word_list = line.split()
                num_words += len(word_list)

                # Count word frequencies
                for word in word_list:
                    word = word.lower().strip(".,!?;:\"'")
                    if word:
                        word_counts[word] = word_counts.get(word, 0) + 1

        print("--- File Analysis Complete ---\n")
        print(f"Total characters: {num_chars}")
        print(f"Total words: {num_words}")
        print(f"Total lines: {num_lines}")
        
        find_most_frequent_word(word_counts)

    except Exception as e:
        print(f"An error occurred: {e}\n")
        sys.exit()

def find_most_frequent_word(word_counts):
    """Finds and prints the most frequently repeated word."""
    if not word_counts:
        print("The file contains no words.")
        return

    most_common_word = max(word_counts, key=word_counts.get)
    max_count = word_counts[most_common_word]

    most_frequent_words = [
        word for word, count in word_counts.items() if count == max_count
    ]

    print("\n--- Word Frequency Analysis ---")
    if len(most_frequent_words) == 1:
        print(f"The most repeated word is: \"{most_common_word}\"")
        print(f"It was repeated {max_count} times.")
    else:
        print(f"There are multiple words with the highest frequency ({max_count} times):")
        for word in most_frequent_words:
            print(f"- \"{word}\"")

if __name__ == "__main__":
    main()