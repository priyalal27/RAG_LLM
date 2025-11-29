from pandas import interval_range


def longest_unique_substring(s):
    seen = {}
    left = 0
    max_len = 0

    for right, char in enumerate(s):
        # If char already seen, move left pointer
        if char in seen and seen[char] >= left:
            left = seen[char] + 1

        # Update last seen index
        seen[char] = right

        # Update max length
        max_len = max(max_len, right - left + 1)

    return max_len


def longest_unique_substring_bruteforce(s):
    max_len = 0
    substr=""

    # check all substrings
    for i in range(len(s)):
        seen = set()
        current_len = 0

        for j in range(i,len(s)):
            if s[j] in seen:
                break
            substr=j
            seen.add(s[j])
            current_len=current_len+1
        max_len = max(max_len, current_len)

    return max_len

longest_unique_substring("abcabcbb")
len_max=longest_unique_substring_bruteforce("abcdabcdbabcdefabc")
print(len_max)