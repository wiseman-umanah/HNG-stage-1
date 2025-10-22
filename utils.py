#!/usr/bin/python
from typing import *
import hashlib
import re


SUPPORTED = [
	"all single word palindromic strings",
	"strings longer than 10 characters",
	"palindromic strings that contain the first vowel",
	"strings containing the letter z"
]

def char_count(string: str) -> int:
	return len(string)


def word_count(string: str) -> int:
	return len(string.split())


def is_palindrome(string: str) -> bool:
	# change string to small letters for case-insensitive check
	return string.lower() == string.lower()[::-1]


def character_freq_map(string: str) -> tuple:
	freq_map = {}
	for char in string:
		if char in freq_map:
			freq_map[char] += 1
		else:
			freq_map[char] = 1
	return (freq_map, len(freq_map))


def generate_hash(string: str) -> str:
	return hashlib.sha256(string.encode()).hexdigest()


def phrase_to_filter(phrase: str):
	filters = {}
	phrase = phrase.lower().strip()

	if "palindromic" in phrase or "palindrome" in phrase:
		filters["is_palindrome"] = True

	match_min = re.search(r'longer than (\d+)', phrase)
	match_max = re.search(r'shorter than (\d+)', phrase)
	if match_min:
		filters["min_length"] = int(match_min.group(1)) + 1
	if match_max:
		filters["max_length"] = int(match_max.group(1)) - 1

	if "single word" in phrase or "one word" in phrase:
		filters["word_count"] = 1
	elif match := re.search(r'(\d+)\s+words?', phrase):
		filters["word_count"] = int(match.group(1))

	if "contain" in phrase or "containing" in phrase:
		if "first vowel" in phrase:
			filters["contains_character"] = "a"
		elif match := re.search(r'letter (\w)', phrase):
			filters["contains_character"] = match.group(1)

	return filters


HASHED_MAPPING = {
	generate_hash(phrase): phrase_to_filter(phrase)
	for phrase in SUPPORTED
}

