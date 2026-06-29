class Board:
    def __init__(self):
        self.spaces = 26
        self.build = self.generateSpaces()

    def generateSpaces(self):
        boardData = {
            0: "START", 1: "Cow", 2: "Cat", 3: "Dog", 4: "Frog", 5: "Seagull", 6: "Whale", 7: "Tiger", 8: "Monkey",
            9: "Giraffe", 10: "Horse", 11: "Spider", 12: "Sloth", 13: "Kangaroo", 14: "Zebra", 15: "MISS A TURN", 
            16: "Hippo", 17: "Bear", 18: "Fox", 19: "Elephant", 20: "Gorilla", 21: "Pigeon", 22: "Shark", 23: "Snake",
            24: "Koala", 25: "Salmon", 26: "Turtle"
        }
        return boardData
    
    def movePlayer(self, currentPos):
        newPosition = currentPos + total % self.spaces
        return newPosition
    
   
                



    



    
    


        
