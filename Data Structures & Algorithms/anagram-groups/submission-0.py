class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_strs = []
        for string in strs:
            sorted_strs.append("".join(sorted(string)))

        # Now I have the list of strings that are sorted
        # Get all the unique words
        unique_words = set(sorted_strs)
        dict_of_indices = {word: [] for word in unique_words}

        for i, string in enumerate(sorted_strs):
            dict_of_indices[string].append(i)

        # Now that I have all the indices, it should be peace max
        final_output = [[strs[index] for index in dict_of_indices[word]] for word in unique_words]
        return final_output

        

