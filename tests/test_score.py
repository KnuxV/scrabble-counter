"""Tests for Scrabble scoring implementation."""
import pytest
from score import get_letter_value, calculate_score, calculate_score_with_multipliers, calculate_score_with_word_multiplier, calculate_score_with_all_multipliers


class TestGetLetterValueLanguage:
    """Tests for language-specific letter values."""

    def test_english_letters(self):
        """Test English letter values."""
        assert get_letter_value('A', "EN") == 1
        assert get_letter_value('Z', "EN") == 10
        assert get_letter_value('K', "EN") == 5

    def test_french_letters(self):
        """Test French letter values."""
        assert get_letter_value('A', "FR") == 1
        assert get_letter_value('Z', "FR") == 10
        assert get_letter_value('Q', "FR") == 8
        assert get_letter_value('X', "FR") == 8

    def test_spanish_letters(self):
        """Test Spanish letter values."""
        assert get_letter_value('E', "ES") == 1
        assert get_letter_value('Z', "ES") == 10
        assert get_letter_value('G', "ES") == 10
        assert get_letter_value('X', "ES") == 10

    def test_italian_letters(self):
        """Test Italian letter values."""
        assert get_letter_value('A', "IT") == 1
        assert get_letter_value('Z', "IT") == 10
        assert get_letter_value('K', "IT") == 0

    def test_case_insensitive_language(self):
        """Test that language codes are case-insensitive."""
        assert get_letter_value('A', "en") == get_letter_value('A', "EN")
        assert get_letter_value('A', "Fr") == get_letter_value('A', "FR")

    def test_unknown_language_falls_back_to_english(self):
        """Test that unknown language falls back to English."""
        assert get_letter_value('A', "XX") == get_letter_value('A', "EN")

    def test_unknown_letter_in_any_language(self):
        """Test that unknown letters return 0 in any language."""
        assert get_letter_value('@', "EN") == 0
        assert get_letter_value('@', "FR") == 0
        assert get_letter_value('@', "ES") == 0
        assert get_letter_value('@', "IT") == 0


class TestPortuguese:
    """Tests for the Portuguese letter values."""

    def test_portuguese_letters(self):
        assert get_letter_value('A', "PT") == 1
        assert get_letter_value('Z', "PT") == 8
        assert get_letter_value('M', "PT") == 1

    def test_portuguese_word_scoring(self):
        assert calculate_score('CASA', "PT") == 5  # C=2, A=1, S=1, A=1


class TestGetLetterValue:
    """Tests for the get_letter_value function."""

    def test_uppercase_letters(self):
        """Test uppercase letters return correct values."""
        assert get_letter_value('A') == 1
        assert get_letter_value('E') == 1
        assert get_letter_value('D') == 2
        assert get_letter_value('G') == 2
        assert get_letter_value('B') == 3
        assert get_letter_value('C') == 3
        assert get_letter_value('M') == 3
        assert get_letter_value('P') == 3
        assert get_letter_value('F') == 4
        assert get_letter_value('H') == 4
        assert get_letter_value('V') == 4
        assert get_letter_value('W') == 4
        assert get_letter_value('Y') == 4
        assert get_letter_value('K') == 5
        assert get_letter_value('J') == 8
        assert get_letter_value('X') == 8
        assert get_letter_value('Q') == 10
        assert get_letter_value('Z') == 10

    def test_lowercase_letters(self):
        """Test lowercase letters return correct values."""
        assert get_letter_value('a') == 1
        assert get_letter_value('e') == 1
        assert get_letter_value('d') == 2
        assert get_letter_value('g') == 2
        assert get_letter_value('b') == 3
        assert get_letter_value('c') == 3
        assert get_letter_value('m') == 3
        assert get_letter_value('p') == 3
        assert get_letter_value('f') == 4
        assert get_letter_value('h') == 4
        assert get_letter_value('v') == 4
        assert get_letter_value('w') == 4
        assert get_letter_value('y') == 4
        assert get_letter_value('k') == 5
        assert get_letter_value('j') == 8
        assert get_letter_value('x') == 8
        assert get_letter_value('q') == 10
        assert get_letter_value('z') == 10

    def test_non_letter_characters(self):
        """Test non-letter characters return 0."""
        assert get_letter_value('1') == 0
        assert get_letter_value('@') == 0
        assert get_letter_value('#') == 0
        assert get_letter_value('$') == 0

    def test_empty_string_returns_0(self):
        """Test that empty string returns 0."""
        # Note: This tests behavior with empty string passed as letter
        # The function .upper() on empty string returns empty string
        # which is not in the dict, so it returns 0
        assert get_letter_value('') == 0

    def test_multiple_characters(self):
        """Test behavior with multiple characters (uses first char only via .upper())."""
        # .upper() on "AB" returns "AB", which is not in dict, so returns 0
        assert get_letter_value('AB') == 0
        assert get_letter_value('ABC') == 0


class TestCalculateScore:
    """Tests for the calculate_score function."""

    def test_simple_word(self):
        """Test scoring for simple words."""
        assert calculate_score('A') == 1
        assert calculate_score('E') == 1
        assert calculate_score('D') == 2
        assert calculate_score('G') == 2

    def test_multi_letter_word(self):
        """Test scoring for multi-letter words."""
        assert calculate_score('CAT') == 5  # C=3, A=1, T=1
        assert calculate_score('DOG') == 5  # D=2, O=1, G=2
        assert calculate_score('BAT') == 5  # B=3, A=1, T=1

    def test_mixed_case_word(self):
        """Test scoring with mixed case letters."""
        assert calculate_score('Python') == 14  # P=3, y=4, t=1, h=4, o=1, n=1
        assert calculate_score('HeLLo') == 8  # H=4, e=1, L=1, L=1, o=1

    def test_empty_string(self):
        """Test scoring for empty string."""
        assert calculate_score('') == 0

    def test_word_with_numbers(self):
        """Test scoring with numbers (numbers score 0)."""
        assert calculate_score('A1') == 1  # A=1, 1=0
        assert calculate_score('TEST123') == 4  # T=1, E=1, S=1, T=1, 1=0, 2=0, 3=0

    def test_word_with_special_characters(self):
        """Test scoring with special characters (score 0)."""
        assert calculate_score('A!') == 1  # A=1, !=0
        assert calculate_score('HELLO!') == 8  # H=4, E=1, L=1, L=1, O=1, !=0

    def test_known_words(self):
        """Test scoring for common words."""
        # AT = 1 + 1 = 2
        assert calculate_score('AT') == 2
        # TO = 1 + 1 = 2
        assert calculate_score('TO') == 2
        # GO = 2 + 1 = 3
        assert calculate_score('GO') == 3
        # DOG = 2 + 1 + 2 = 5
        assert calculate_score('DOG') == 5
        # CAT = 3 + 1 + 1 = 5
        assert calculate_score('CAT') == 5
        # ZOO = 10 + 1 + 1 = 12
        assert calculate_score('ZOO') == 12
        # QUIZ = 10 + 1 + 1 + 8 = 22
        assert calculate_score('QUIZ') == 22
        # JAZZ = 8 + 1 + 10 + 10 = 29
        assert calculate_score('JAZZ') == 29

    def test_long_word(self):
        """Test scoring for longer words."""
        # PYTHON = 3 + 4 + 1 + 4 + 1 + 1 = 14
        assert calculate_score('PYTHON') == 14
        # Scrabble high scorers
        # ABCDEFGHIJKLMNOPQRSTUVWXYZ = 87
        assert calculate_score('ABCDEFGHIJKLMNOPQRSTUVWXYZ') == 87

    def test_whitespace_handling(self):
        """Test how whitespace is handled."""
        # Space is not in values dict, so returns 0
        assert calculate_score('A B') == 4  # A=1, space=0, B=3 = 4

    def test_single_letter_words(self):
        """Test all single letter words."""
        # 1-point letters
        for letter in 'AEIOULNRST':
            assert calculate_score(letter) == 1
            assert calculate_score(letter.lower()) == 1
        
        # 2-point letters
        for letter in 'DG':
            assert calculate_score(letter) == 2
            assert calculate_score(letter.lower()) == 2
        
        # 3-point letters
        for letter in 'BCMP':
            assert calculate_score(letter) == 3
            assert calculate_score(letter.lower()) == 3
        
        # 4-point letters
        for letter in 'FHVWY':
            assert calculate_score(letter) == 4
            assert calculate_score(letter.lower()) == 4
        
        # 5-point letters
        for letter in 'K':
            assert calculate_score(letter) == 5
            assert calculate_score(letter.lower()) == 5
        
        # 8-point letters
        for letter in 'JX':
            assert calculate_score(letter) == 8
            assert calculate_score(letter.lower()) == 8
        
        # 10-point letters
        for letter in 'QZ':
            assert calculate_score(letter) == 10
            assert calculate_score(letter.lower()) == 10


class TestCalculateScoreLanguage:
    """Tests for language-specific scoring."""

    def test_english_word_scoring(self):
        """Test word scoring in English."""
        assert calculate_score('CAT', "EN") == 5
        assert calculate_score('ZOO', "EN") == 12
        assert calculate_score('PYTHON', "EN") == 14

    def test_french_word_scoring(self):
        """Test word scoring in French."""
        assert calculate_score('CAT', "FR") == 5
        assert calculate_score('CHEVAL', "FR") == 14

    def test_spanish_word_scoring(self):
        """Test word scoring in Spanish."""
        assert calculate_score('CASA', "ES") == 6
        assert calculate_score('JARRA', "ES") == 12

    def test_italian_word_scoring(self):
        """Test word scoring in Italian."""
        assert calculate_score('CANE', "IT") == 6
        assert calculate_score('ZEBRA', "IT") == 16

    def test_mixed_case_with_language(self):
        """Test mixed case with different languages."""
        assert calculate_score('cAt', "EN") == calculate_score('CAT', "EN")
        assert calculate_score('cAt', "FR") == calculate_score('CAT', "FR")

    def test_default_language_is_english(self):
        """Test that default language is English."""
        assert calculate_score('CAT') == calculate_score('CAT', "EN")


class TestEdgeCases:
    """Edge case tests for Scrabble scoring."""

    def test_very_long_word(self):
        """Test with a very long word."""
        long_word = "A" * 100
        assert calculate_score(long_word) == 100

    def test_non_ascii_characters(self):
        """Test with non-ASCII characters (should return 0)."""
        # CAFE = 9, and \x80 (0x80) is not in values dict, so returns 0
        assert calculate_score('CAFE\x80') == 9  # C=3, A=1, F=4, E=1, \x80=0
        # Ñ is not in the dict, so scores 0; O scores 1
        assert calculate_score('ÑOÑO') == 2  # Ñ=0, O=1, Ñ=0, O=1 = 2

    def test_unicode_characters(self):
        """Test with various unicode characters."""
        assert calculate_score('αβγ') == 0  # Greek letters not in dict
        assert calculate_score('日本語') == 0  # Japanese characters not in dict


class TestCalculateScoreWithMultipliers:
    """Tests for the calculate_score_with_multipliers function."""

    def test_no_multipliers(self):
        """Test that without multipliers, results match calculate_score."""
        word = "CAT"
        assert calculate_score_with_multipliers(word) == calculate_score(word)
        assert calculate_score_with_multipliers(word, {}) == calculate_score(word)

    def test_double_letter_multiplier(self):
        """Test double letter score multipliers."""
        # Position 1 doubled: C=3, A(2x)=2, T=1 = 6
        assert calculate_score_with_multipliers('CAT', {1: 2}) == 6
        # Position 0 doubled: C(2x)=6, A=1, T=1 = 8
        assert calculate_score_with_multipliers('CAT', {0: 2}) == 8
        # Position 2 doubled: C=3, A=1, T(2x)=2 = 6
        assert calculate_score_with_multipliers('CAT', {2: 2}) == 6

    def test_triple_letter_multiplier(self):
        """Test triple letter score multipliers."""
        # Position 1 tripled: C=3, A(3x)=3, T=1 = 7
        assert calculate_score_with_multipliers('CAT', {1: 3}) == 7
        # Position 0 tripled: C(3x)=9, A=1, T=1 = 11
        assert calculate_score_with_multipliers('CAT', {0: 3}) == 11

    def test_multiple_multipliers(self):
        """Test multiple letter multipliers."""
        # C=3, A(2x)=2, T(2x)=2 = 7
        assert calculate_score_with_multipliers('CAT', {1: 2, 2: 2}) == 7
        # C(2x)=6, A(3x)=3, T=1 = 10
        assert calculate_score_with_multipliers('CAT', {0: 2, 1: 3}) == 10

    def test_longer_word_multipliers(self):
        """Test multipliers on longer words."""
        # PYTHON: P=3, Y=4, T=1, H=4, O=1, N=1 = 14
        # Position 1 (Y) doubled: P=3, Y(2x)=8, T=1, H=4, O=1, N=1 = 18
        assert calculate_score_with_multipliers('PYTHON', {1: 2}) == 18
        # Position 0 (P) doubled: P(2x)=6, Y=4, T=1, H=4, O=1, N=1 = 17
        assert calculate_score_with_multipliers('PYTHON', {0: 2}) == 17

    def test_edge_case_empty_word(self):
        """Test with empty word."""
        assert calculate_score_with_multipliers('') == 0
        assert calculate_score_with_multipliers('', {0: 2}) == 0

    def test_edge_case_single_letter(self):
        """Test single letter with multiplier."""
        assert calculate_score_with_multipliers('A', {0: 2}) == 2
        assert calculate_score_with_multipliers('A', {0: 3}) == 3
        assert calculate_score_with_multipliers('Z', {0: 2}) == 20

    def test_case_insensitive_with_multipliers(self):
        """Test that case is handled correctly with multipliers."""
        # python vs PYTHON should give same score with same multipliers
        assert calculate_score_with_multipliers('python', {0: 2}) == calculate_score_with_multipliers('PYTHON', {0: 2})

    def test_non_existent_position(self):
        """Test that non-existent positions don't affect scoring."""
        # Position 10 doesn't exist in "CAT", should be ignored
        assert calculate_score_with_multipliers('CAT', {10: 2}) == calculate_score('CAT')

    def test_mixed_case_with_multipliers(self):
        """Test mixed case words with multipliers."""
        # HeLLo: H=4, e=1, L=1, L=1, o=1 = 8
        # Position 0 (H) doubled: H(2x)=8, e=1, L=1, L=1, o=1 = 12
        assert calculate_score_with_multipliers('HeLLo', {0: 2}) == 12


class TestCalculateScoreWithWordMultiplier:
    """Tests for the calculate_score_with_word_multiplier function."""

    def test_no_word_multiplier(self):
        """Test with word multiplier of 1 (no change)."""
        assert calculate_score_with_word_multiplier('CAT') == calculate_score('CAT')
        assert calculate_score_with_word_multiplier('CAT', 1) == calculate_score('CAT')

    def test_double_word_score(self):
        """Test double word score multiplier."""
        # CAT = 3 + 1 + 1 = 5, doubled = 10
        assert calculate_score_with_word_multiplier('CAT', 2) == 10
        # DOG = 2 + 1 + 2 = 5, doubled = 10
        assert calculate_score_with_word_multiplier('DOG', 2) == 10

    def test_triple_word_score(self):
        """Test triple word score multiplier."""
        # CAT = 5, tripled = 15
        assert calculate_score_with_word_multiplier('CAT', 3) == 15
        # ZOO = 12, tripled = 36
        assert calculate_score_with_word_multiplier('ZOO', 3) == 36

    def test_empty_word(self):
        """Test with empty word."""
        assert calculate_score_with_word_multiplier('') == 0
        assert calculate_score_with_word_multiplier('', 2) == 0

    def test_single_letter(self):
        """Test single letter with word multiplier."""
        assert calculate_score_with_word_multiplier('A', 2) == 2
        assert calculate_score_with_word_multiplier('A', 3) == 3
        assert calculate_score_with_word_multiplier('Z', 2) == 20

    def test_known_words(self):
        """Test word multipliers on known words."""
        # PYTHON = 14, doubled = 28
        assert calculate_score_with_word_multiplier('PYTHON', 2) == 28
        # QUIZ = 22, tripled = 66
        assert calculate_score_with_word_multiplier('QUIZ', 3) == 66
        # JAZZ = 29, doubled = 58
        assert calculate_score_with_word_multiplier('JAZZ', 2) == 58


class TestCalculateScoreWithAllMultipliers:
    """Tests for the calculate_score_with_all_multipliers function."""

    def test_only_word_multiplier(self):
        """Test with only word multiplier, no letter multipliers."""
        assert calculate_score_with_all_multipliers('CAT', None, 2) == 10
        assert calculate_score_with_all_multipliers('CAT', {}, 3) == 15

    def test_only_letter_multipliers(self):
        """Test with only letter multipliers, no word multiplier."""
        assert calculate_score_with_all_multipliers('CAT', {1: 2}) == 6
        assert calculate_score_with_all_multipliers('CAT', {0: 2}) == 8

    def test_both_multipliers(self):
        """Test with both letter and word multipliers."""
        # CAT with A(2x) = 3 + 2 + 1 = 6, then doubled = 12
        assert calculate_score_with_all_multipliers('CAT', {1: 2}, 2) == 12
        # CAT with C(2x) and A(3x) = 6 + 3 + 1 = 10, then tripled = 30
        assert calculate_score_with_all_multipliers('CAT', {0: 2, 1: 3}, 3) == 30

    def test_empty_word(self):
        """Test with empty word and multipliers."""
        assert calculate_score_with_all_multipliers('', None, 2) == 0
        assert calculate_score_with_all_multipliers({}, {0: 2}, 2) == 0

    def test_mixed_case_with_both(self):
        """Test mixed case with both multipliers."""
        # HeLLo = 8, position 0 doubled then word doubled
        # H=4, e=1, L=1, L=1, o=1 = 8, position 0 doubled = 8+1+1+1+1 = 12, word doubled = 24
        assert calculate_score_with_all_multipliers('HeLLo', {0: 2}, 2) == 24