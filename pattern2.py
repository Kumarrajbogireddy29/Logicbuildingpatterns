class Solution:
    def pattern2(self,N):
        for i in range(N):
            for j in range(i+1):
                print("*", end = " ")
            print()
if __name__ == "__main__":
    sol = Solution()
    N= 5
    sol.pattern2(N)