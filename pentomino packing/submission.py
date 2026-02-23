# import sys

width, height = [int(x) for x in input().split()]

def transpose(mat):
    new_mat = []
    for y in mat: new_mat.append([0] * len(mat[0]))
    
    for y in range(len(mat)):
        for x in range(len(mat[0])):
            new_mat[x][y] = mat[y][x]
    return new_mat

def mirror(mat):
    new_mat = []
    for y in range(len(mat[0])):
        new_mat.append(mat[y][::-1])
    return new_mat

def rot90_matrix(mat, amount = 1):
    if amount > 0: return rot90_matrix(mirror(transpose(mat)), amount-1)
    else: return mat

pentos = {
    "F": [[0, 1, 1],
          [1, 1, 0],
          [0, 1, 0]],
    
    "I": [[1, 0, 0, 0, 0],
          [1, 0, 0, 0, 0],
          [1, 0, 0, 0, 0],
          [1, 0, 0, 0, 0],
          [1, 0, 0, 0, 0]],
    
    "L": [[1, 0, 0, 0],
          [1, 0, 0, 0],
          [1, 0, 0, 0],
          [1, 1, 0, 0]],
    
    "N": [[0, 1, 0, 0],
          [0, 1, 0, 0],
          [1, 1, 0, 0],
          [1, 0, 0, 0]],
    
    "P": [[1, 1, 0],
          [1, 1, 0],
          [1, 0, 0]],
    
    "T": [[1, 1, 1],
          [0, 1, 0],
          [0, 1, 0]],
    
    "U": [[1, 0, 1],
          [1, 1, 1],
          [0, 0, 0]],
    
    "V": [[1, 0, 0],
          [1, 0, 0],
          [1, 1, 1]],
    
    "W": [[1, 0, 0],
          [1, 1, 0],
          [0, 1, 1]],
    
    "X": [[0, 1, 0],
          [1, 1, 1],
          [0, 1, 0]],
    
    "Y": [[1, 0, 0, 0],
          [1, 1, 0, 0],
          [1, 0, 0, 0],
          [1, 0, 0, 0]],
    
    "Z": [[1, 1, 0],
          [0, 1, 0],
          [0, 1, 1]],
}

def penW(p):
    return len(pentominoes[p][0])
def penH(p):
    return len(pentominoes[p])

more_pentos = {}
for pento in pentos:
    current_shape = pentos[pento]
    for flipped in range(2):
        if flipped == 1: current_shape = mirror(current_shape)
        else: current_shape = mirror(mirror(current_shape)) # I use double mirror as a matrix duplicator.. sorryy...
        
        for rotated in range(4):
            savable_shape = rot90_matrix(current_shape, amount=rotated)
            more_pentos[(pento, flipped, rotated)] = savable_shape
            
            
# print(f"{sys.getsizeof(more_pentos)=}")

# for a given assignment for a single pentomino,
# it eliminates a few assignments for other pentominoes.
# 
# for two pentomino assignments,
# we can take the inner join for the "forbiddens" of those pentominoes
# to create a wider set

pent_domains = {} # pento ID to [flipped(0:1), rotated(0:3), x(0:w-1), y(0:h-1)]

for pent_id in pentos:
    for flipped in range(1):
        for rotated in range(4):
            for y in range(height):
                for x in range(width):
                    pent_domains[pent_id] = [flipped, rotated, x, y]

        
def make_cell_domains(pent_domains):
    domains = [] # 2d grid
    for y in range(height):
        row = [set() for _ in range(width)]
        
    for pent in pent_domains:
        pent_shape = pentos[pent]
        for locX in range(penW(pent)):
            for locY in range(penH(pent)):
                

# # start with basic overlapping removal between every pair of pentominoes
# for pent_id in pentos:
#     for flipped in pentos[pent_id][0]:
#         for rotated in pentos[pent_id][1]:
#             for y in pentos[pent_id][2]:
#                 for x in pentos[pent_id][3]:
#                     
# 
