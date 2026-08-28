
import argparse

def get_letter_value(letter: str, lang: str = "EN") -> int:
    """Get the point value for a letter in a given language"""
    values = {
        "EN": {
            'A': 1, 'E': 1, 'I': 1, 'O': 1, 'U': 1, 'L': 1, 'N': 1, 'S': 1, 'T': 1, 'R': 1,
            'D': 2, 'G': 2,
            'B': 3, 'C': 3, 'M': 3, 'P': 3,
            'F': 4, 'H': 4, 'V': 4, 'W': 4, 'Y': 4,
            'K': 5,
            'J': 8, 'X': 8,
            'Q': 10, 'Z': 10
        },
        "FR": {
            'A': 1, 'E': 1, 'I': 1, 'O': 1, 'U': 1, 'L': 1, 'N': 1, 'S': 1, 'T': 1, 'R': 1,
            'D': 2, 'G': 2, 'M': 3,
            'B': 3, 'C': 3, 'P': 3,
            'F': 4, 'H': 4, 'V': 4,
            'J': 8, 'Q': 8, 'X': 8,
            'K': 10, 'W': 10, 'Y': 10, 'Z': 10
        },
        "ES": {
            'E': 1, 'A': 1, 'I': 1, 'O': 1, 'U': 1, 'L': 1, 'N': 1, 'S': 1, 'T': 1, 'R': 1,
            'D': 2, 'G': 2,
            'C': 3, 'B': 3, 'M': 3, 'P': 3,
            'F': 4, 'H': 4, 'V': 4, 'Y': 4,
            'J': 8, 'Q': 8,
            'G': 10, 'X': 10, 'Z': 10
        },
        "IT": {
            'A': 1, 'E': 1, 'I': 1, 'O': 1, 'U': 1, 'L': 1, 'N': 1, 'S': 1, 'T': 1, 'R': 1,
            'D': 2, 'G': 2,
            'B': 3, 'C': 3, 'M': 3, 'P': 3,
            'F': 4, 'H': 4, 'V': 4, 'W': 4, 'Y': 4,
            'J': 8, 'X': 8,
            'Q': 10, 'Z': 10
        },
        "DE": {
            'A': 1, 'D': 1, 'E': 1, 'I': 1, 'N': 1, 'R': 1, 'S': 1, 'T': 1, 'U': 1,
            'G': 2, 'H': 2, 'L': 2, 'O': 2,
            'B': 3, 'M': 3, 'W': 3, 'Z': 3,
            'C': 4, 'F': 4, 'K': 4, 'P': 4,
            'J': 6, 'V': 6,
            'X': 8,
            'Q': 10, 'Y': 10
        }
    }
    lang_values = values.get(lang.upper(), values["EN"])
    return lang_values.get(letter.upper(), 0)

def calculate_score(word: str, lang: str = "EN") -> int:
    """Calculate the total score for a word in a given language"""
    total = 0
    for letter in word:
        total += get_letter_value(letter, lang)
    return total

def calculate_score_with_multipliers(word: str, multipliers: dict[int, int] | None = None, lang: str = "EN") -> int:
    """Calculate score with letter position multipliers
    
    Args:
        word: The word to score
        multipliers: Dict mapping 0-based positions to multiplier (2 or 3)
        lang: Language code (EN, FR, ES, IT)
    
    Returns:
        Total score with multipliers applied
    """
    total = 0
    for i, letter in enumerate(word):
        base_value = get_letter_value(letter, lang)
        if multipliers and i in multipliers:
            total += base_value * multipliers[i]
        else:
            total += base_value
    return total

def calculate_score_with_word_multiplier(word: str, word_multiplier: int = 1, lang: str = "EN") -> int:
    """Calculate score with a word-level multiplier (e.g., double/triple word score)
    
    Args:
        word: The word to score
        word_multiplier: Multiplier for the entire word (default 1, usually 2 or 3)
        lang: Language code (EN, FR, ES, IT)
    
    Returns:
        Total score with word multiplier applied
    """
    base_score = calculate_score(word, lang)
    return base_score * word_multiplier

def calculate_score_with_all_multipliers(
    word: str, 
    letter_multipliers: dict[int, int] | None = None,
    word_multiplier: int = 1,
    lang: str = "EN"
) -> int:
    """Calculate score with both letter and word multipliers
    
    Args:
        word: The word to score
        letter_multipliers: Dict mapping 0-based positions to letter multiplier (2 or 3)
        word_multiplier: Multiplier for the entire word (default 1, usually 2 or 3)
        lang: Language code (EN, FR, ES, IT)
    
    Returns:
        Total score with all multipliers applied
    """
    base_score = calculate_score_with_multipliers(word, letter_multipliers, lang)
    return base_score * word_multiplier

def main() -> None:
    parser = argparse.ArgumentParser(description="Calculate Scrabble word scores")
    parser.add_argument("word", help="The word to score")
    parser.add_argument("-l", "--lang", default="EN", choices=["EN", "FR", "ES", "IT", "DE"],
                        help="Language code (default: EN)")
    parser.add_argument("-d", "--double", action="store_true",
                        help="Double word score")
    parser.add_argument("-t", "--triple", action="store_true",
                        help="Triple word score")
    args = parser.parse_args()
    
    multiplier = 1
    if args.double:
        multiplier = 2
    elif args.triple:
        multiplier = 3
    
    score = calculate_score_with_word_multiplier(args.word, multiplier, args.lang)
    print(f"The word '{args.word}' ({args.lang}) scores {score} points")

if __name__ == "__main__":
    main()
