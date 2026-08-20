
def get_letter_value(letter: str) -> int:
    """Get the point value for a letter"""
    values = {
        'A': 1, 'E': 1, 'I': 1, 'O': 1, 'U': 1, 'L': 1, 'N': 1, 'S': 1, 'T': 1, 'R': 1,
        'D': 2, 'G': 2,
        'B': 3, 'C': 3, 'M': 3, 'P': 3,
        'F': 4, 'H': 4, 'V': 4, 'W': 4, 'Y': 4,
        'K': 5,
        'J': 8, 'X': 8,
        'Q': 10, 'Z': 10
    }
    return values.get(letter.upper(), 0)

def calculate_score(word: str) -> int:
    """Calculate the total score for a word"""
    total = 0
    for letter in word:
        total += get_letter_value(letter)
    return total

def calculate_score_with_multipliers(word: str, multipliers: dict[int, int] | None = None) -> int:
    """Calculate score with letter position multipliers
    
    Args:
        word: The word to score
        multipliers: Dict mapping 0-based positions to multiplier (2 or 3)
    
    Returns:
        Total score with multipliers applied
    """
    total = 0
    for i, letter in enumerate(word):
        base_value = get_letter_value(letter)
        if multipliers and i in multipliers:
            total += base_value * multipliers[i]
        else:
            total += base_value
    return total

def calculate_score_with_word_multiplier(word: str, word_multiplier: int = 1) -> int:
    """Calculate score with a word-level multiplier (e.g., double/triple word score)
    
    Args:
        word: The word to score
        word_multiplier: Multiplier for the entire word (default 1, usually 2 or 3)
    
    Returns:
        Total score with word multiplier applied
    """
    base_score = calculate_score(word)
    return base_score * word_multiplier

def calculate_score_with_all_multipliers(
    word: str, 
    letter_multipliers: dict[int, int] | None = None,
    word_multiplier: int = 1
) -> int:
    """Calculate score with both letter and word multipliers
    
    Args:
        word: The word to score
        letter_multipliers: Dict mapping 0-based positions to letter multiplier (2 or 3)
        word_multiplier: Multiplier for the entire word (default 1, usually 2 or 3)
    
    Returns:
        Total score with all multipliers applied
    """
    base_score = calculate_score_with_multipliers(word, letter_multipliers)
    return base_score * word_multiplier

def main() -> None:
    word = "PYTHON"
    score = calculate_score(word)
    print(f"The word '{word}' scores {score} points")

if __name__ == "__main__":
    main()
