class StringUtils:
    def reverse(self, text):
        """Reverse the given string."""
        return text[::-1]

    def is_palindrome(self, text):
        """Check if the string is a palindrome (ignoring spaces and case)."""
        if not text:
            return True
        cleaned = text.replace(" ", "").lower()
        return cleaned == cleaned[::-1]

    def count_words(self, text):
        """Count the number of words in the string."""
        if not text.strip():
            return 0
        return len(text.split())

    def count_character(self, text, char):
        """Count occurrences of a character in the text (case sensitive)."""
        return text.count(char)