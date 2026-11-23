class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        count = 0
        count_w = 0
        start = 0
        res = float('inf')

        for i in range(len(blocks)):
            if blocks[i] == "W":
                count_w += 1
            count += 1
            if count == k:
                res = min(res, count_w)
                print(f"countw: {count_w}, count: {count}")
                if blocks[start] == "W":
                    count_w -= 1
                start += 1
                count -= 1
        return res