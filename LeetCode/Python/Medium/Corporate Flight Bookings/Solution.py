class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
       
        arr = [0] * n
        for start,end,update in bookings:
            arr[start - 1]  += update

            if end  < n:
                arr[end] -= update
        res =  [0] * n
        res[0] = arr[0]

        for i in range(1,n):
            res[i]= res[i-1] + arr[i]
        return res
    
        


        