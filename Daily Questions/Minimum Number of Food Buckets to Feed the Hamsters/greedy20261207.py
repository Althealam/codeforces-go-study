# 遇到了一个仓鼠 hamsters[i] = 'H'
# 1. 如果左边有桶，则跳过 hamsters[i-1] = 'B' continue
# 2. 如果左边没有桶，先在右边放桶 hamsters[i+1] = 'B'
# 如果右边不能放，再放左边：hamsters[i-1] = 'B'
# 4. 左右都不能放，则返回-1

# 贪心：优先在右边放桶，因为可以同时喂两只仓鼠

# 时间复杂度：
# 1. 字符串转换为列表 O(n)
# 2. 遍历所有位 O(n)
# 总时间复杂度：O(n)

# 空间复杂度：
# 1. 创建arr：O(n)
# 总空间复杂度：O(n)
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        arr = list(hamsters)
        ans = 0
        for i in range(len(arr)):
            if arr[i] == 'H': # 遇到了一只仓鼠，优先将桶放在右边
                if i>0 and arr[i-1] == 'B': # 左边有桶，这个仓鼠喂饱了
                    continue
                if i<len(arr)-1 and arr[i+1] == '.': # 左边没桶，右边也没桶
                    arr[i+1] = 'B'
                    ans+=1
                elif i>0 and arr[i-1] == '.': # 左边没桶
                    arr[i-1] = 'B'
                    ans+=1
                else:
                    return -1
        return ans

                    


