class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        sortednums = sorted(nums)

        def _swap(j,k):
            tmp = sortednums[j]
            sortednums[j] = sortednums[k]
            sortednums[k] = tmp
        k = 0
        print(f"begin: {sortednums}")
        for i in range(len(nums)):
            print(f"i: {i}, k: {k}, {len(nums)-k - 1}")
            if i == (len(nums) - k - 1):
                print(f"breaking...")
                break
            if sortednums[i] == val:
                _swap(-1*k-1,i)
                k+=1
        for i in range(len(nums)):
            nums[i] = sortednums[i]
        return len(nums)-k
        