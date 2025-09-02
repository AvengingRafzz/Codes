# class Multiset:

#     def __init__(self):
#         self.data = {}
    
#     def add(self, val):
#         if val in self.data:
#             self.data[val] += 1
#         else:
#             self.data[val] = 1

#     def remove(self, val):
#         if val in self.data:
#             self.data[val] -= 1
#             if self.data[val] == 0:
#                 del self.data[val]
        
#     def __contains__(self, val):
#         return val in self.data

#     def __len__(self, val):
#         return sum(self.data.values())

# if __name__ == "__main__":
#     pass

def numCells(grid):
    rows = len(grid)
    cols = len(grid[0])
    count = 0

    # Directions for 8 neighbors (row, col)
    directions = [
        (-1, -1), (-1, 0), (-1, 1),   # upper row
        (0, -1),          (0, 1),     # same row
        (1, -1), (1, 0), (1, 1)       # lower row
    ]

    for i in range(rows):
        for j in range(cols):
            current = grid[i][j]
            neighbours = []

            for directrow, directcols in directions:
                neighbouri, neighbourj = i + directrow, j + directcols
                if 0 <= neighbouri < rows and 0 <= neighbourj < cols:
                    neighbours.append(grid[neighbouri][neighbourj])

            if all(current > neighbour for neighbour in neighbours):
                count += 1

    return count
