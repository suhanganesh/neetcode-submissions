class MyHashMap:

    def __init__(self):
        self.nums = {}

    def put(self, key: int, value: int) -> None:
        self.nums[key]=value

    def get(self, key: int) -> int:
        if key not in self.nums: 
            return -1
        return self.nums.get(key)

    def remove(self, key: int) -> None:
        self.nums.pop(key,None)
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)