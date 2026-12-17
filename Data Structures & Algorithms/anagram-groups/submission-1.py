class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # Two strings are anagrams if their sorted characters are equal.
        # Sorting takes O(m log m), where m = length of the string.
        def isAnagram(a, b):
            return sorted(a) == sorted(b)

        n = len(strs)

        # Tracks strings that have already been added to an anagram group.
        # This prevents processing the same string multiple times.
        visited = [False] * n

        res = []

        # Pick each unvisited string as the representative of a new group.
        for i in range(n):

            # Already included in a previous anagram group -> skip.
            if visited[i]:
                continue

            # Start a new group with the current string.
            group = [strs[i]]
            visited[i] = True

            # Compare the current string with all strings that come after it.
            for j in range(i + 1, n):

                # If both strings are anagrams, add to the same group.
                if not visited[j] and isAnagram(strs[i], strs[j]):
                    group.append(strs[j])

                    # Mark as visited so it isn't grouped again.
                    visited[j] = True

            # Once all remaining strings have been checked,
            # add the completed group to the result.
            res.append(group)

        return res
