import copy


class Ai:
    def __init__(self, shape):
        self.shape = shape
        self.X = shape[0]
        self.Y = shape[1]

    def decide(self, state):
        gameState = GameState(self.shape, 'Ai', available_moves=self.available_moves(state), moves=state)
        depth = 2
        if gameState.shape[0] == 8:
            if len(gameState.available_moves) <= 90:
                depth = 3
            else: depth = 2
        elif len(gameState.available_moves) >= 100:
            depth = 1
        return self.max(gameState, depth)[1]

    def min(self,gamestate, depth):
        if not gamestate.available_moves:
            return 0, gamestate
        elif depth == 0:
            return 0, gamestate
        best_score = float('inf')
        s = None
        can_box1, can_box2 = self.can_box(gamestate)
        if can_box1:
            gamestate.available_moves.remove(can_box2)
            gamestate.moves.append(can_box2)
            x = -10 + self.min(gamestate, depth - 1)[0]
            gamestate.available_moves.append(can_box2)
            gamestate.moves.remove(can_box2)
            return x, can_box2
        for move in gamestate.available_moves:
            gamestate.moves.append(move)
            gamestate.available_moves.remove(move)
            score, check = self.max(gamestate, depth - 1)
            gamestate.moves.remove(move)
            gamestate.available_moves.append(move)
            if score < best_score:
                best_score = score
                s = move
        return best_score, s

    def max(self, gamestate, depth):
        if not gamestate.available_moves:
            return 0, gamestate
        elif depth == 0:
            return 0, gamestate
        can_box1, can_box2 = self.can_box(gamestate)
        if can_box1:
            gamestate.available_moves.remove(can_box2)
            gamestate.moves.append(can_box2)
            x = 10 + self.max(gamestate, depth - 1)[0]
            gamestate.available_moves.append(can_box2)
            gamestate.moves.remove(can_box2)
            return x, can_box2
        best_score = float('-inf')
        for move in gamestate.available_moves:
            gamestate.moves.append(move)
            gamestate.available_moves.remove(move)
            score, check = self.min(gamestate, depth - 1)
            gamestate.moves.remove(move)
            gamestate.available_moves.append(move)
            if score > best_score:
                s = move
                best_score = score
        return best_score, s

    def check_box_completed(self, move, gameState):
        (x1, y1), (x2, y2) = move
        if x1 == x2:  # vertical
            # print('is vertical')
            if abs(y2 - y1) != 1:
                # print('wrong horizontal line')
                return False
            ytemp = min(y1, y2)
            if (x1 + 1) > self.shape[0]:
                return False
            if gameState.line_exists(x1 + 1, ytemp, x1 + 1, ytemp + 1) and gameState.line_exists(x1 + 1, ytemp + 1, x1,ytemp + 1) and gameState.line_exists(x1, ytemp, x1 + 1, ytemp):
                return True
            elif gameState.line_exists(x1 - 1, ytemp, x1 - 1, ytemp + 1) and gameState.line_exists(x1 - 1, ytemp + 1,x1,ytemp + 1) and gameState.line_exists(x1, ytemp, x1 - 1, ytemp):
                return True
        elif y1 == y2:
            # print('is horizontal')
            if abs(x2 - x1) != 1:
                # print('wrong vertical line')
                return False
            xmin = min(x1, x2)
            if (y1 + 1) > self.shape[1]:
                return False
            if gameState.line_exists(xmin, y1, xmin, y1 + 1) and gameState.line_exists(xmin + 1, y1, xmin + 1,y1 + 1) and gameState.line_exists(
                    xmin + 1, y1 + 1, xmin, y1 + 1):
                return True
            elif gameState.line_exists(xmin, y1, xmin, y1 - 1) and gameState.line_exists(xmin + 1, y1 - 1, xmin,y1 - 1) and gameState.line_exists(xmin + 1, y1 - 1, xmin + 1, y1):
                return True
        return False

    def can_box(self, gameState):  # tashkhis 3 tayi ha
        for available in gameState.available_moves:
            if self.check_box_completed(available, gameState):
                return True, available
        return False, None

    def available_moves(self,moves):
        movestemp = []
        for y in range(self.shape[0]):
            for x in range(self.shape[1]):
                if x < self.shape[1] - 1 and ((y, x), (y, x + 1)) not in moves and ((y, x+1), (y, x)) not in moves:
                    movestemp.append(((y, x), (y, x + 1)))
                if y < self.shape[0] - 1 and ((y, x), (y + 1, x)) not in moves and ((y + 1, x), (y, x)) not in moves:
                    movestemp.append(((y, x), (y + 1, x)))
        return movestemp


class GameState:
    def __init__(self, shape, current_player, available_moves, moves):
        self.shape = shape
        self.current_player = current_player
        self.available_moves = available_moves
        self.moves = moves

    def line_exists(self, x, y, x2, y2):
        line = ((x, y), (x2, y2))
        if line in self.moves:
            return True
        m = (line[1], line[0])
        if m in self.moves:
            return True
        return False

