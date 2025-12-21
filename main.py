from stats import count_words, text_from_book, sorted_dictionaries

def get_book_text(filepath):
	with open(filepath) as f:
		file_contents = f.read()
	return file_contents

def main():
	text = get_book_text('books/frankenstein.txt')

	num_words = count_words(text)
	print("============ BOOKBOT ============")
	print(f"Analyzing book found at books/frankenstein.txt...")
	print("----------- Word Count ----------")
	print(f"Found {num_words} total words")

	chars = text_from_book(text)
	chars_sorted_list = sorted_dictionaries(chars)
	for item in chars_sorted_list:
 		if item["char"].isalpha():
    			print(f"{item['char']}: {item['num']}")
			
	print("============= END ===============")
main()