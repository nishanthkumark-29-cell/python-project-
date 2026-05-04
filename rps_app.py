import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Screen setup
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Rock Paper Scissors App")
font = pygame.font.Font(None, 74)
small_font = pygame.font.Font(None, 36)
clock = pygame.time.Clock()

class RPSApp:
    def __init__(self):
        self.user_choice = None
        self.computer_choice = None
        self.result = None
        self.user_score = 0
        self.computer_score = 0
        self.choices = {'rock': 'Rock', 'paper': 'Paper', 'scissors': 'Scissors'}
        self.buttons = {
            'rock': pygame.Rect(100, 250, 200, 80),
            'paper': pygame.Rect(350, 250, 200, 80),
            'scissors': pygame.Rect(600, 250, 200, 80),
            'quit': pygame.Rect(300, 450, 200, 80)
        }

    def get_computer_choice(self):
        return random.choice(list(self.choices.keys()))

    def determine_winner(self, user, computer):
        if user == computer:
            return "Draw!"
        elif (user == 'rock' and computer == 'scissors') or \
             (user == 'scissors' and computer == 'paper') or \
             (user == 'paper' and computer == 'rock'):
            return "You Win!"
        else:
            return "Computer Wins!"

    def draw_button(self, rect, text, color=WHITE):
        pygame.draw.rect(screen, color, rect)
        pygame.draw.rect(screen, BLACK, rect, 3)
        text_surf = small_font.render(text, True, BLACK)
        text_rect = text_surf.get_rect(center=rect.center)
        screen.blit(text_surf, text_rect)

    def run(self):
        running = True
        while running:
            screen.fill(GRAY)
            
            # Title
            title = font.render("Rock Paper Scissors", True, BLACK)
            screen.blit(title, (150, 50))
            
            # Scores
            score_text = small_font.render(f"You: {self.user_score}  Computer: {self.computer_score}", True, BLACK)
            screen.blit(score_text, (250, 150))
            
            # Buttons
            self.draw_button(self.buttons['rock'], 'ROCK')
            self.draw_button(self.buttons['paper'], 'PAPER')
            self.draw_button(self.buttons['scissors'], 'SCISSORS')
            self.draw_button(self.buttons['quit'], 'QUIT', RED)
            
            # Result display
            if self.result:
                result_surf = font.render(self.result, True, GREEN if "Win" in self.result else RED)
                screen.blit(result_surf, (200, 350))
                choice1 = small_font.render(f"You: {self.choices[self.user_choice]}", True, BLACK)
                choice2 = small_font.render(f"PC: {self.choices[self.computer_choice]}", True, BLACK)
                screen.blit(choice1, (250, 420))
                screen.blit(choice2, (450, 420))
                pygame.draw.rect(screen, WHITE, (300, 520, 200, 50))
                play_again = small_font.render("Click to Play Again", True, BLACK)
                screen.blit(play_again, (310, 530))
            
            pygame.display.flip()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    
                    if self.result:
                        if 300 < pos[0] < 500 and 520 < pos[1] < 570:
                            self.result = None
                            self.user_choice = None
                            self.computer_choice = None
                        continue
                    
                    for choice, rect in self.buttons.items():
                        if rect.collidepoint(pos):
                            if choice == 'quit':
                                running = False
                            else:
                                self.user_choice = choice
                                self.computer_choice = self.get_computer_choice()
                                self.result = self.determine_winner(self.user_choice, self.computer_choice)
                                if "You Win" in self.result:
                                    self.user_score += 1
                                elif "Computer Wins" in self.result:
                                    self.computer_score += 1
            
            clock.tick(60)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    app = RPSApp()
    app.run()

