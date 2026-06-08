from string.templatelib import convert


def get_total_words(content: str) -> int:
	words = content.split()
	count = 0
	for word in words:
		count += 1
	return count

def count_words(content: str) -> dict[str, int]:
	count_char = {}
	lower_content = content.lower()
	for character in lower_content:
		if character not in count_char:
			count_char[character] = 0
		count_char[character] += 1

	return count_char

def sort_on(items):
	return items["num"]

def count_chars(chars: dict[str, int]):
	converteds = []
	for char in chars:
		if char.isalpha():
			temp = {}
			temp["name"] = char
			temp["num"] = chars[char]
			converteds.append(temp)

	# print()
	converteds.sort(reverse=True, key=sort_on)
	# print(converteds[0]["name"], converteds[0]["num"])
	return converteds
