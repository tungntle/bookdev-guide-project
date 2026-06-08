from stats import get_total_words, count_words, count_chars
import sys

def get_book_text(file_path: str) -> str:
	with open(file_path) as f:
		file_contents = f.read()
	return file_contents

def main():
	if len(sys.argv) < 2:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)

	content = get_book_text(sys.argv[1])
	num_words = get_total_words(content)
	chars = count_words(content)

	#report
	print("============ BOOKBOT ============")
	print(f"Analyzing book found at {sys.argv[1]}..")
	print("----------- Word Count ----------")
	print(f"Found {num_words} total words")
	print("--------- Character Count -------")
	results = count_chars(chars)
	for record in results:
		print(f"{record["name"]}: {record["num"]}")

	print("============= END ===============")



main()