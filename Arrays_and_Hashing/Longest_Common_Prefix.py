class Solution:
    # faster solution
    def longestCommonPrefix(self, strs: list[str]) -> str:
        # assume first string as prefic
        prefix = strs[0]

        # check subsequent strings
        for i in range(1, len(strs)):

            # to minimize character comparisons
            loop_len = min(len(prefix), len(strs[i]))

            if loop_len == 0:
                return ""

            for j in range(loop_len):

                # if character mismatch then shrink the prefix
                if prefix[j] != strs[i][j]:
                    prefix = prefix[0:j]
                    break

            # Needed to check if prefix doesn't change while comapring characters
            if j == loop_len - 1:
                prefix = prefix[0:loop_len]

        return prefix


    def longestCommonPrefix2(self, strs: list[str]) -> str:

        prefix = strs[0]

        for i in range(1, len(strs)):

            if strs[i] == "":
                return ""

            j = 0
            while j < len(prefix) and j < len(strs[i]) and prefix[j] == strs[i][j]:
                j += 1

            prefix = prefix[0:j]
        return prefix




sol = Solution()

print(sol.longestCommonPrefix(["flower","flow","flight"]))