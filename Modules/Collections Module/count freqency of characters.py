# from collections import Counter, defaultdict

# dictt = {
#     'a': 2,
#     's': 3,
#     'g': 10,
#     'k': 40,
# }
# nums = [1,2,3,34,4,21,3,3,1,3,4]
# count = Counter(nums)  # dictionary return

# dictt.update([('d', 2)])

# dictt1 = {
#     1: 2,
#     3: 4,
#     5: 10
# }

# dictt1.update(count.most_common(2))
# print(dictt1)


# count.update([10,8,3,10,8])

# print(list(count.elements()), count)


# # Anagram
# s1 = 'cbaebabacd'
# s2 = 'acb'

# print(Counter(s1) == Counter(s2))


# dictList = defaultdict(list)

# # dictList.setdefault('Python', [90])

# dictList['Python'].append('High Level Programming Language')
# print(dictList)

# print(dictList['Java'])


class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        totalScore = 0
        for i in range(len(limits)):
            count = word.count(chars[i])
            totalScore += min(count, limits[i])

        return totalScore

word = "aaaaaba"
chars = "abc"
limits = [1,2,5]
print(Solution().calculateScore(word, chars, limits))