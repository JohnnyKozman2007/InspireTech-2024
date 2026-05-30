import pygame
import random
import time
import sys

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
LEVEL_BACKGROUND = (200, 200, 255)  # Light blue for level slides
BUTTON_COLOR = (100, 200, 100)
BUTTON_HOVER_COLOR = (150, 250, 150)

# Set up the display
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Cognitive Training Game")

# Font setup
font = pygame.font.Font(None, 48)

def draw_text(surface, text, size, x, y, color=BLACK):
    """Draw text centered at (x, y)"""
    font = pygame.font.Font(None, size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect(center=(x, y))
    surface.blit(text_surface, text_rect)

def draw_button(surface, text, rect, color, hover_color):
    """Draw a button and handle hover effects"""
    mouse_x, mouse_y = pygame.mouse.get_pos()
    if rect.collidepoint(mouse_x, mouse_y):
        pygame.draw.rect(surface, hover_color, rect)
    else:
        pygame.draw.rect(surface, color, rect)
    
    draw_text(surface, text, 36, rect.centerx, rect.centery)

def display_slide(title, description):
    """Display a full-screen slide with a title and description"""
    screen.fill(LEVEL_BACKGROUND)
    draw_text(screen, title, 48, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50)
    draw_text(screen, description, 36, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50)
    pygame.display.flip()
    time.sleep(3)

def memory_game(difficulty):
    """Memory game where the user has to remember a sequence of letters"""
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    sequence = [random.choice(letters) for _ in range(difficulty)]
    
    # Ensure no consecutive letters are the same
    while any(sequence[i] == sequence[i+1] for i in range(len(sequence) - 1)):
        sequence = [random.choice(letters) for _ in range(difficulty)]
    
    user_sequence = []

    # Display sequence
    screen.fill(WHITE)
    draw_text(screen, "Remember this sequence:", 48, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50)
    for i, letter in enumerate(sequence):
        draw_text(screen, letter, 72, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50)
        pygame.display.flip()
        time.sleep(1)
        screen.fill(WHITE)
        pygame.display.flip()
        time.sleep(0.5)

    # Get user input
    start_time = time.time()
    while len(user_sequence) < difficulty:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key >= pygame.K_a and event.key <= pygame.K_z:
                    user_sequence.append(chr(event.key).upper())
    
    if user_sequence == sequence:
        draw_text(screen, "Correct!", 48, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    else:
        draw_text(screen, f"Incorrect! The sequence was {''.join(sequence)}", 36, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    
    pygame.display.flip()
    time.sleep(3)

def speed_reaction_time_test():
    """Speed reaction time test where the user clicks on the word 'NOW' as quickly as possible"""
    screen.fill(WHITE)
    draw_text(screen, "Get ready...", 48, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    pygame.display.flip()
    time.sleep(random.uniform(1, 3))  # Random wait time before prompt

    # Generate random position for "NOW"
    while True:
        screen.fill(WHITE)
        # Random position
        x = random.randint(100, SCREEN_WIDTH - 100)
        y = random.randint(100, SCREEN_HEIGHT - 100)
        draw_text(screen, "NOW!", 72, x, y, GREEN)
        pygame.display.flip()
        start_time = time.time()

        clicked = False
        while not clicked:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mx, my = event.pos
                    if (x - 100 < mx < x + 100) and (y - 50 < my < y + 50):
                        reaction_time = time.time() - start_time
                        draw_text(screen, f"Your reaction time: {reaction_time:.2f} seconds", 48, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
                        pygame.display.flip()
                        time.sleep(2)
                        return

def simple_math_quiz(difficulty):
    """Math quiz with increasing difficulty and multiple-choice questions"""
    def generate_question(difficulty):
        operations = ['+', '-', '*', '/']
        op = random.choice(operations)
        if op == '/':
            num1 = random.randint(1, 10 * difficulty)
            num2 = random.randint(1, num1)
            question = f"{num1} {op} {num2}"
            answer = num1 // num2
        else:
            num1 = random.randint(1, 10 * difficulty)
            num2 = random.randint(1, 10 * difficulty)
            question = f"{num1} {op} {num2}"
            answer = int(eval(question))
        return question, answer

    def display_question(question, options, correct_answer):
        screen.fill(WHITE)
        draw_text(screen, question, 48, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100)
        button_rects = []
        for i, option in enumerate(options):
            button_rect = pygame.Rect(150, 300 + i * 60, 500, 50)
            button_rects.append(button_rect)
            draw_button(screen, str(option), button_rect, BUTTON_COLOR, BUTTON_HOVER_COLOR)
        pygame.display.flip()
        return button_rects, correct_answer

    score = 0
    for _ in range(5):  # Five questions
        question, correct_answer = generate_question(difficulty)
        options = [correct_answer, correct_answer + random.randint(-10, 10), correct_answer + random.randint(-10, 10)]
        random.shuffle(options)
        
        start_time = time.time()
        button_rects, answer = display_question(question, options, correct_answer)
        
        while True:
            elapsed_time = time.time() - start_time
            if elapsed_time > 5:  # Time limit for each question
                break
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mx, my = event.pos
                    for i, rect in enumerate(button_rects):
                        if rect.collidepoint(mx, my):
                            if options[i] == answer:
                                result_text = "Correct!"
                                result_color = GREEN
                                score += 1
                            else:
                                result_text = f"Incorrect! The correct answer was: {answer}"
                                result_color = RED
                            screen.fill(WHITE)
                            draw_text(screen, result_text, 48, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, result_color)
                            pygame.display.flip()
                            time.sleep(2)
                            break
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()
    
    # Display final score
    screen.fill(WHITE)
    draw_text(screen, f"Your final score is {score}/5", 48, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    pygame.display.flip()
    time.sleep(5)

def main():
    # Level 1: Memory Game
    display_slide("Level 1: Memory Game", "Remember the sequence of letters. ")
    for difficulty in [4, 6, 8]:  # Three levels with increasing difficulty
        for _ in range(3):  # Three rounds for each level
            memory_game(difficulty)
    
    # Level 2: Speed Reaction Time Test
    display_slide("Level 2: Speed Reaction Time Test", "Click on the word 'NOW' as quickly as possible.")
    for _ in range(3):  # Three rounds for Level 2
        speed_reaction_time_test()
    
    # Level 3: Math Quiz
    display_slide("Level 3: Math Quiz", "Solve 5 math problems.")
    simple_math_quiz(difficulty=2)
    
    # End of the game
    display_slide("Congratulations!", "You've completed the game!")
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
