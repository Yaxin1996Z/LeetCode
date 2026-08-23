"""
hw case089
"""

# 某工厂使用激光刀切割材料。激光刀具有开启和关闭两种状态，并可转向和移动。支持的指令如下：
# O——开启激光刀（即“OPEN”），指令执行后激光刀处于开启状态
# C——关闭激光刀（即“CLOSE”），指令执行后激光刀处于关闭状态
# M——移动（即“MOVE”），指令执行后激光刀向当前方向前进一段距离，若激光刀处于开启状态，则切割材料，否则只移动不切割
# U，D，L，R——改变激光刀的前进方向、但不移动，分别表示向上、下、左、右转向
# 给定一块高为height，宽为width的材料，激光刀初始位置在材料的左下角，初始方向向下（D），初始状态为关闭。

# 请计算完成操作指令后，材料上被切割出了多少个1*1的正方形。

# 注意：输入数据保证激光刀始终在材料初始范围内，可在材料边上，即：激光刀位置[row,col]满足0<=row<=height，0<=col<=width。

# 输入1：
# height=3
# width=4
# operations="MRMOMDMLMUMCRMODMC"
# distances = [1,1,2,1,2,2,1,2]
# 输出：3
'''
3
4
MRMOMDMLMUMCRMODMC
1,1,2,1,2,2,1,2
'''

# 输入2：
# height=3
# width=4
# operations="MRMOMDMLMUMC"
# distances = [1,1,2,1,2,2]
# 输出：0
'''
3
4
MRMOMDMLMUMC
1,1,2,1,2,2
'''

# 输入3：
# height=3
# width=3
# operations="MROMDMLMUMRMDMRMUMLMC"
# distances = [1,2,1,2,1,1,1,1,1,1]
# 输出：2

'''
3
3
MROMDMLMUMRMDMRMUMLMC
1,2,1,2,1,1,1,1,1,1
'''

class Solution:

    directions = {'U': (0, -1), 'D': (0, 1), 'L': (-1, 0), 'R': (1, 0)}

    def __init__(self, height, width):
        self.line_h = [[0] * width for _ in range(height + 1)]
        self.line_h[0] = [1] * width
        self.line_h[-1] = [1] * width

        self.line_v = [[0] * height for _ in range(width + 1)]
        self.line_v[0] = [1] * height
        self.line_v[-1] = [1] * height

        self.height = height
        self.width = width

    def get_unit_block_num(self, operations, distances):
        self.oprates(operations, distances)
        result = 0
        for i in range(self.height):
            for j in range(self.width):
                if self.line_h[i][j] == 1 and self.line_h[i + 1][j] == 1 and \
                    self.line_v[j][i] == 1 and self.line_v[j + 1][i] == 1:
                    result += 1
        return result
    
    def oprates(self, operations, distances):
        posx, posy = 0, 0
        isOpen = False
        dir = 'D'
        idxDist = 0
        for op in operations:
            if op in 'UDLR':
                dir = op
            elif op == 'O':
                isOpen = True
            elif op == 'C':
                isOpen = False
            else:
                dx, dy = self.directions[dir]
                newx = posx + dx * distances[idxDist]
                newy = posy + dy * distances[idxDist]
                if isOpen:
                    self.line_h[posy][min(posx, newx):max(posx, newx)] = [1] * abs(newx - posx)
                    self.line_v[posx][min(posy, newy):max(posy, newy)] = [1] * abs(newy - posy)
                posx, posy = newx, newy
                idxDist += 1

if __name__ == "__main__":
    height = int(input().strip())
    width = int(input().strip())
    operations = input()
    distances = list(map(int, input().strip().split(',')))
    solution = Solution(height, width)
    print(solution.get_unit_block_num(operations, distances))