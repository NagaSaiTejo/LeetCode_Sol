class Solution:
    def candy(self, ratings: list[int]) -> int:
        n=len(ratings)
        total=1 
        i=1 
        while i<n:
            if ratings[i]==ratings[i-1]:
                total+=1 
                i+=1 
                continue 
            up=1 
            while i<n and ratings[i]>ratings[i-1]:
                up+=1 
                total+=up 
                i+=1 
            down=1 
            while i<n and ratings[i]<ratings[i-1]:
                total+=down 
                down+=1 
                i+=1 
            if down>up:
                total+=down-up 
        return total