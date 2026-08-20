"""Tests for Scrabble scoring implementation."""
import pytest
from score import get_letter_value, calculate_score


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