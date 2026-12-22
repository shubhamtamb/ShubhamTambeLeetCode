class Solution(object):
    def generate(self, numRows):
        arr = []

        for i in range(1, numRows+1):
            row = []

            for j in range(1, i+1):
                if j == 1 or j == i:
                    row.append(1)
                else:
                    row.append(arr[-1][j-2] + arr[-1][j-1])

            arr.append(row)

        return arr
        

                
       
        