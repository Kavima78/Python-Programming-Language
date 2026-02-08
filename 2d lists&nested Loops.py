#2d lists - rows and column (lists of lists)
#normal list is number_grid=[1,2,3,4,5] thats it
#this number grid lists  has 4 elements means 4 lists
#this grid has 4 rows and 3 columns
number_grid =[
    [1,2,3],
    [4,5,6],
    [7,8,9],
    [0]
]
##print(number_grid[0][0])
#print(number_grid[2][1])

for row in number_grid:
    print(row)

#but

for row in number_grid:
    for col in row:
        print(col)
