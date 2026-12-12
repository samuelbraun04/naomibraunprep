'''"We want a simple Snake game that runs in the terminal. A snake moves around a board, eats food and grows. Build it however you think makes sense."'''


#I am going to craete a 101 by 10 grid with 4 random food positions. 
#the four food positions will be randomized at the start of the game
#any time the snakes position land s on the coordinates of a food its length attribute will grow by 1

class Snake:
    def __init__(self, length=1, position=(0, 0)):
        self.length = length
        self.position = position

    def move(self, direction):
        x, y = self.position
        if direction == 'up':
            self.position = (x, y - 1)
        elif direction == 'down':
            self.position = (x, y + 1)
        elif direction == 'left':
            self.position = (x - 1, y)
        elif direction == 'right':
            self.position = (x + 1, y)

    def grow(self):
        self.length += 1

class CreateGrid:
    def __init__(self, width=10, height=10):
        self.width = width
        self.height = height
        self.food_positions = self.generate_food_positions()

    def generate_food_positions(self):
        import random
        food_positions = set()
        while len(food_positions) < 4:
            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)
            food_positions.add((x, y))
        return food_positions

    def display(self, snake):
        for y in range(self.height):
            for x in range(self.width):
                if (x, y) == snake.position:
                    print('S', end='')  # Snake's position
                elif (x, y) in self.food_positions:
                    print('F', end='')  # Food position
                else:
                    print('.', end='')  # Empty space
            print()  # New line after each row

# Example usage
if __name__ == "__main__":
    snake = Snake()
    grid = CreateGrid()

    while True:
        grid.display(snake)
        direction = input("Enter direction (up, down, left, right): ").strip().lower()
        if direction not in ('up', 'down', 'left', 'right'):
            print("Invalid direction:", repr(direction))
            continue
        snake.move(direction)

        # Ensure the snake doesn't move out of bounds
        x, y = snake.position
        if x < 0 or x >= grid.width or y < 0 or y >= grid.height:
            print("Out of bounds! Game over.")
            exit()

        # Check if the snake has eaten food
        if snake.position in grid.food_positions:
            snake.grow()
            grid.food_positions.remove(snake.position)  # Remove the food that was eaten
            print("Yum! The snake grew to length:", snake.length)

        # Clear the screen for the next frame (optional)
        print("\033[H\033[J", end="")  # ANSI escape code to clear the terminal
