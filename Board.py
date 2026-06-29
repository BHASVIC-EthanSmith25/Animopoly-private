class Board:
    def __init__(self):
        self.spaces = 26
        self.build = self.generateSpaces()

    def generateSpaces(self):
        boardData = {
            0: "START", 15: "MISS A TURN"
        }
        for i in range(self.spaces):
            if i not in boardData:
                boardData[i] = ""

        return boardData
    
    def movePlayer(self, currentPos):
        newPosition = currentPos + diceRoll
        return newPosition
    
    
grid = [["" for i in range(8)] for i in range(7)]
print(grid)


    
    


        
