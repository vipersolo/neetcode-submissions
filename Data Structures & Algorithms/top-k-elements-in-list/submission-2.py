class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen={}
        most_frequent=[]
        count=0
        for num in nums:
            seen[num] = seen.get(num,0) + 1
        
        for key in sorted(seen,key=seen.get,reverse=True):
            count+=1
            if count > k :
                break;
            most_frequent.append(key)

        return most_frequent


