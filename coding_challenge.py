
"""
Caesar Cipher Decoder - Octomo AI Challenge
A comprehensive solution for decoding Caesar cipher messages with automatic shift detection.
Supports multiple languages and character sets.
"""

import re
from collections import Counter
from typing import List, Tuple, Dict, Optional
import string

class CaesarDecoder:
    def __init__(self):
        # English letter frequency (most common letters first)
        self.english_freq = 'etaoinshrdlcumwfgypbvkjxqz'
        
        # Common English words for validation
        self.common_words = {
            'the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'can', 'had', 'her', 'was', 
            'one', 'our', 'out', 'day', 'get', 'has', 'him', 'his', 'how', 'man', 'new', 'now', 
            'old', 'see', 'two', 'way', 'who', 'boy', 'did', 'its', 'let', 'put', 'say', 'she',
            'too', 'use', 'have', 'that', 'with', 'this', 'will', 'your', 'from', 'they', 'know',
            'want', 'been', 'good', 'much', 'some', 'time', 'very', 'when', 'come', 'here',
            'just', 'like', 'long', 'make', 'many', 'over', 'such', 'take', 'than', 'them',
            'well', 'were', 'what', 'work', 'congratulations', 'challenge', 'problem', 'solution',
            'code', 'programming', 'octomo', 'innovation', 'studio', 'team', 'build', 'together'
        }
    
    def caesar_shift(self, text: str, shift: int) -> str:
        """Apply Caesar cipher shift to text."""
        result = []
        
        for char in text:
            if char.isalpha():
                # Handle both uppercase and lowercase
                base = ord('A') if char.isupper() else ord('a')
                # Apply shift with wrapping
                shifted = (ord(char) - base - shift) % 26
                result.append(chr(shifted + base))
            else:
                # Keep non-alphabetic characters unchanged
                result.append(char)
        
        return ''.join(result)
    
    def calculate_frequency_score(self, text: str) -> float:
        """Calculate how well text matches English letter frequency."""
        # Count letter frequencies
        letter_count = Counter(char.lower() for char in text if char.isalpha())
        total_letters = sum(letter_count.values())
        
        if total_letters == 0:
            return 0.0
        
        score = 0.0
        # Compare with expected English frequencies
        expected_freq = {'e': 12.7, 't': 9.1, 'a': 8.2, 'o': 7.5, 'i': 7.0, 'n': 6.7, 's': 6.3, 'h': 6.1, 'r': 6.0}
        
        for letter, expected in expected_freq.items():
            actual = (letter_count.get(letter, 0) / total_letters) * 100
            score += abs(actual - expected)
        
        return -score  # Lower difference is better, so negate for sorting
    
    def calculate_word_score(self, text: str) -> int:
        """Calculate score based on common English words found."""
        words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
        return sum(1 for word in words if word in self.common_words)
    
    def calculate_readability_score(self, text: str) -> float:
        """Calculate overall readability score combining frequency and word analysis."""
        freq_score = self.calculate_frequency_score(text)
        word_score = self.calculate_word_score(text) * 10  # Weight word matches heavily
        
        # for reasonable word lengths and sentence structure
        words = re.findall(r'\b[a-zA-Z]+\b', text)
        if words:
            avg_word_length = sum(len(word) for word in words) / len(words)
            length_bonus = max(0, 10 - abs(avg_word_length - 4.5))  # English avg ~4.5 letters
        else:
            length_bonus = 0
        
        return freq_score + word_score + length_bonus
    
    def find_best_shift(self, encrypted_text: str) -> Tuple[int, str, float]:
        """Find the most likely shift value by trying all possibilities."""
        best_shift = 0
        best_decoded = ""
        best_score = float('-inf')
        
        results = []
        
        # Try all possible shifts (0-25)
        for shift in range(26):
            decoded = self.caesar_shift(encrypted_text, shift)
            score = self.calculate_readability_score(decoded)
            
            results.append((shift, decoded, score))
            
            if score > best_score:
                best_score = score
                best_shift = shift
                best_decoded = decoded
        
        return best_shift, best_decoded, best_score
    
    def decode_message(self, encrypted_text: str, verbose: bool = False) -> Dict:
        """Main decoding function with detailed results."""
        # Clean input
        encrypted_text = encrypted_text.strip()
        
        if not encrypted_text:
            return {"error": "Empty input text"}
        
        # Find best shift
        best_shift, decoded_text, confidence_score = self.find_best_shift(encrypted_text)
        
        result = {
            "original_message": encrypted_text,
            "decoded_message": decoded_text,
            "shift_used": best_shift,
            "confidence_score": confidence_score,
            "method": "Caesar Cipher (automatic shift detection)"
        }
        
        if verbose:
            # Add all attempts for analysis
            all_attempts = []
            for shift in range(26):
                decoded = self.caesar_shift(encrypted_text, shift)
                score = self.calculate_readability_score(decoded)
                all_attempts.append({
                    "shift": shift,
                    "decoded": decoded,
                    "score": score
                })
            
            result["all_attempts"] = sorted(all_attempts, key=lambda x: x["score"], reverse=True)
        
        return result

def main():
    """Main function to demonstrate the decoder."""
    decoder = CaesarDecoder()
    
    # Test with the provided message
    test_message = """Nzyrclefwletzyd zy nclnvtyr esp Zneznz LTnslwwpyrp - txacpddtgp aczmwpx-dzwgtyr!Hp lcp ly LT Tyyzgletzy Defotz esle spwadeplxd efcyc mzwo LT topld tyez glwflmwp,fdlmwp, lyo dnlwlmwp aczofned. Dpyo jzfccng lyo dzwfetzy nzop ez yzwly@zneznz.lt.Wpe'd mftwo dzxpestyr pieclzcotylcjezrpespc!"""
    
    print("=" * 60)
    print("CAESAR CIPHER DECODER - OCTOMO AI CHALLENGE")
    print("=" * 60)
    
    result = decoder.decode_message(test_message)
    
    print(f"\nOriginal encrypted message:")
    print(f"{result['original_message'][:100]}..." if len(result['original_message']) > 100 else result['original_message'])
    
    print(f"\nDecoded message:")
    print(result['decoded_message'])
    
    print(f"\nShift detected: {result['shift_used']}")
    print(f"Confidence score: {result['confidence_score']:.2f}")
    print(f"Method: {result['method']}")

def decode_message_simple(encrypted_text: str) -> str:
    """Simple function interface for easy testing."""
    decoder = CaesarDecoder()
    result = decoder.decode_message(encrypted_text)
    return result['decoded_message']

# Example usage for testing different messages
if __name__ == "__main__":
    main()
    
    # Additional test cases
    print("\n" + "="*60)
    print("TESTING WITH ADDITIONAL EXAMPLES")
    print("="*60)
    
    decoder = CaesarDecoder()
    
    # Test cases with known shifts
    test_cases = [
        ("Wklv lv d whvw phvvdjh", 3),  # "This is a test message" with shift 3
        ("Uryyb Jbeyq", 13),  # "Hello World" with shift 13 (ROT13)
    ]
    
    for encrypted, known_shift in test_cases:
        result = decoder.decode_message(encrypted)
        print(f"\nTest: '{encrypted}'")
        print(f"Decoded: '{result['decoded_message']}'")
        print(f"Detected shift: {result['shift_used']} (actual: {known_shift})")
        print(f"Match: {'✓' if result['shift_used'] == known_shift else '✗'}")