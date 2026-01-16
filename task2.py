"""
Task 2: Extending the prefix tree functionality
Implementing the count_words_with_suffix and has_prefix methods
"""

from trie import Trie


class Homework(Trie):
    def count_words_with_suffix(self, pattern) -> int:
        """
        Counts the number of words ending with the given pattern (suffix).

        Args:
            pattern: Suffix to search for (string)

        Returns:
            Number of words with the given suffix

        Raises:
            TypeError: If pattern is not a string

            ValueError: If pattern is empty
        """

        # Input data validation
        if not isinstance(pattern, str):
            raise TypeError("Pattern must be a string")
        
        if not pattern:
            raise ValueError("Pattern can't be empty")
        
        # Getting all the words from the tree
        all_words = self.get_all_words()

        # Count words ending with a given suffix
        # Important: we take into account the case of characters
        count = 0
        for word in all_words:
            if word.endswith(pattern):
                count += 1
        return count
    
    def has_prefix(self, prefix) -> bool:
        """
        Checks for words with the given prefix.

        Args:
            prefix: Prefix to check (string)

        Returns:
            True if at least one word with the given prefix exists,
            False otherwise

        Raises:
            TypeError: If prefix is not a string
            ValueError: If prefix is empty
        """
        # Input data validation
        if not isinstance(prefix, str):
            raise TypeError("Prefix must be a string")
        if not prefix:
            raise ValueError("Prefix cannot be empty")
        
        # We go through the tree according to the prefix
        node = self.root

        for char in prefix:
            if char not in node.children:
                # If there is no symbol, then there is no prefix
                return False
            node = node.children[char]

        # If we have reached the end of the prefix, we check if there are words further
        # This can be done in two ways:
        # 1. Check if the current node is the end of a word
        # 2. Check if the current node has child nodes

        # If the current node is the end of a word, the prefix is ​​found
        if node.is_end_of_word:
            return True
        # If there are child nodes - means there are words with this prefix
        if node.children:
            return True
        return False
    
def run_basic_tests():
    """ Basic tests for checking functionality """
    print("START BASIC TESTS")
    print("="*80)

    trie = Homework()
    words = ["apple", "application", "banana", "cat"]

    print("\nAdding words to the tree:")
    for i, word in enumerate(words):
        trie.put(word, i)
        print(f" Added: {word} (value: {i})")

    print("\n" + "="*80)
    print("Method Tests count_words_with_suffix:")
    print("-"*80)

    test_cases_suffix = [
        ("e", 1, "apple"),
        ("ion", 1, "application"),
        ("a", 1, "banana"),
        ("at", 1, "cat"),
        ("le", 1, "apple"),
        ("xyz", 0, "no words"),
        ("app", 0, "no words"),
    ]

    for pattern, expected, description in test_cases_suffix:
        result = trie.count_words_with_suffix(pattern)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status} | Suffix '{pattern}': expected {expected}, received {result} ({description})")
        assert result == expected, f"Failed for suffix '{pattern}'"

    print("\n" + "-"*80)
    print("Merhod Tests has_prefix:")
    print("-"*80)

    test_cases_prefix = [
        ("app", True, "apple, application"),
        ("bat", False, "no words"),
        ("ban", True, "banana"),
        ("ca", True, "cat"),
        ("apple", True, "apple"),
        ("application", True, "application"),
        ("appl", True, "apple, application"),
        ("z", False, "no words"),
    ]

    for prefix, expected, description in test_cases_prefix:
        result = trie.has_prefix(prefix)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status} | Prefix '{prefix}': expected {expected}, received {result} ({description})")
        assert result == expected, f"Failed for prefix '{prefix}"

    print("\n" + "="*80)
    print("ALL BASIC TESTS PASSED SUCCESSFULLY!")
    print("="*80)

def run_edge_case_tests():
    """ Edge tests and error handling """
    print("\n\n LAUNCH OF TESTS OF EXTREME CASES")
    print("="*80)

    trie = Homework()

    # Add test data
    test_words = [
        "test", "testing", "tester", "tested",
        "Tea", "tea", "TEA", # different registers
        "a", "ab", "abc", "abcd", # different lenghts
    ]

    for i, word in enumerate(test_words):
        trie.put(word, i)

    print("\n Tests words is added")

    # Tests for case dependence
    print("\n" + "-"*80)
    print("TESSTS FOR CASE DEPENDENCE")
    print("-"*80)

    # count_words_with_suffix must be case sensitive
    # We have "Tea" and "tea" - both ending in "ea"
    result_ea = trie.count_words_with_suffix("ea")
    assert result_ea == 2, f"Should find 'Tea' and 'rea', got {result_ea}"
    print("PASS | Suffix 'ea': found 2(Tea, tea)")

    assert trie.count_words_with_suffix("EA") == 1, "Should find only 'Tea'"
    print("PASS | Suffix 'EA': founded 1 (TEA)")

    # has_prefix must be case sensitive
    assert trie.has_prefix("Te") == True, "Should find 'Tea'"
    print("PASS | Prefix 'Te': True (Tea)")

    assert trie.has_prefix("TE") == True, "Should find 'TEA'"
    print("PASS | Prefix 'TE': True (TEA)")

    assert trie.has_prefix("te") == True, "Should find 'test', 'testing', etc."
    print("PASS | Prefix 'te': True (test, testing, tester, tested, tea)")

    # Error handling tests
    print("\n" + "-"*80)
    print("ERROR HANDLING TESTS")
    print("-"*80)

    # Test TypeError for count_words_with_suffix
    try:
        trie.count_words_with_suffix(123)
        print("FAIL | No error occurred for the number pattern")
        assert False
    except TypeError as e:
        print(f" PASS | TypeError for numeric pattern: {e}")

    # Test ValueError for empty suffix
    try:
        trie.count_words_with_suffix("")
        print("FAIL | No error occured for empty pattern")
        assert False
    except ValueError as e:
        print(f"PASS | ValueError for empty pattern: {e}")

    # Test TypeError for has_prefix
    try:
        trie.has_prefix(None)
        print("FAIL | No erroe occured for None prefix")
        assert False
    except TypeError as e:
        print(f"PASS | TypeError for None prefix: {e}")

    # Test ValueError for empty prefix
    try:
        trie.has_prefix("")
        print("FAIL | No error occured for empty prefix")
        assert False
    except ValueError as e:
        print(f"PASS | ValueError for empty prefix: {e}")

    # Performance tests with big data
    print("\n" + "-"*80)
    print("PERFORMANCE TESTS:")
    print("-"*80)

    large_trie = Homework()

    # Adding many words
    import time
    num_words = 10000
    start_time = time.time()

    for i in range(num_words):
        word = f"word{i}"
        large_trie.put(word, i)

    insert_time = time.time() - start_time
    print(f"Added {num_words} words in {insert_time:.4f} seconds")

    # A suffix search test on a large set
    start_time = time.time()
    count = large_trie.count_words_with_suffix("99")
    suffix_time = time.time() - start_time
    print(f"Suffix search completed in {suffix_time:.4f} seconds ({count} words found)")

    # Prefix search test on a large set
    start_time = time.time()
    has_pref = large_trie.has_prefix("word99")
    prefix_time = time.time() - start_time
    print(f"Prefix search completed in {prefix_time:.6f} seconds (result: {has_pref})")

    print("\n" + "="*80)
    print("ALL TESTS OF EXTREME CASES PASSED SUCCESSFULLY!")
    print("="*80)

if __name__ == "__main__":
    # We run the basic tests (from the task)
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

     # Checking the number of words ending with a given suffix
    assert trie.count_words_with_suffix("e") == 1 # apple
    assert trie.count_words_with_suffix("ion") == 1 # application
    assert trie.count_words_with_suffix("a") == 1 # banana
    assert trie.count_words_with_suffix("at") == 1 # cat

    # Prefix check
    assert trie.has_prefix("app") == True # apple, application
    assert trie.has_prefix("bat") == False
    assert trie.has_prefix("ban") == True # banana
    assert trie.has_prefix("ca") == True # cat

    print("All basic checks from the template have been passed!")
    print("\n")

    # We run advanced tests
    run_basic_tests()
    run_edge_case_tests()
    