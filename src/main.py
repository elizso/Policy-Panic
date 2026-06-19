from game import Game
import interface
import pygame
import sys
from data import ministers

pygame.init()

WIDTH, HEIGHT = 1200, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Policy Panic")

clock = pygame.time.Clock()
pygame.font.init()
font = pygame.font.Font(None, 32)
mid_font = pygame.font.Font(None, 28)
small_font = pygame.font.Font(None, 24)
game = Game()

running = True
while running :

    screen.fill((30, 35, 45))
    policy_buttons = []
    policies = game.getPolicies()
    minister_buttons = []

    for i, policy in enumerate(policies):
        rect = pygame.Rect(500, 100 + i * 120, 450, 80)
        policy_buttons.append((rect, i))

    for i, minister in enumerate(ministers.ministers):
        rect = pygame.Rect(320, 190 + i * 140, 560, 110)
        minister_buttons.append((rect, i))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()

            if game.chooseMinister:
                for rect, ministerInd in minister_buttons:
                    if rect.collidepoint(mouse_pos):
                        game.choose_minister(ministerInd)
            else:
                for rect, policyInd in policy_buttons:
                    if rect.collidepoint(mouse_pos) and not game.isOver:
                        game.take_turn(policyInd)


    title = font.render("Policy Panic", True, (255, 255, 255))
    screen.blit(title, (30, 30))

    stats = {
        "Budget": game.getBudget(),
        "Approval": game.getApproval(),
        "GDP": game.getGDP(),
        "Inequality": game.getIneq(),
        "Happiness": game.getHappy()
    }

    interface.draw_text(screen, "Policy Panic", 30, 30, font)
    interface.draw_text(screen, f"Year: {game.getYear()}", 30, 70, small_font)

    y = 120
    for stat, value in stats.items():
        interface.draw_text(screen, f"{stat}: {value}", 30, y, font)
        y += 45

    interface.draw_text(screen, "Choose a policy:", 500, 50, font)

    if game.chooseMinister:
        screen.fill((20, 22, 30))

        interface.draw_text(screen, "Cabinet Appointment", 420, 80, font)
        interface.draw_text(screen, "Choose your Treasurer", 430, 120, small_font, (220, 220, 220))

        for rect, ministerInd in minister_buttons:
            pygame.draw.rect(screen, (70, 80, 105), rect, border_radius=12)
            pygame.draw.rect(screen, (210, 210, 210), rect, width=2, border_radius=12)

            minister = ministers.ministers[ministerInd] 

            interface.draw_text(screen, minister.name, rect.x + 20, rect.y + 20, font)
            interface.draw_text(screen, minister.description, rect.x + 20, rect.y + 60, small_font, (230, 230, 230))

        pygame.display.flip()
        clock.tick(60)
        continue

    for rect, policyInd in policy_buttons:
        pygame.draw.rect(screen, (70, 80, 100), rect, border_radius=8)
        pygame.draw.rect(screen, (200, 200, 200), rect, width=2, border_radius=8)

        policy = policies[policyInd]

        interface.draw_text(screen, policy.name, rect.x + 15, rect.y + 12, small_font)

        effects_text = ", ".join(
            [f"{stat} {change:+}" for stat, change in policy.effects.items()]
        )
        interface.draw_text(screen, effects_text, rect.x + 15, rect.y + 45, small_font, (220, 220, 220))

    if game.eventHappened:
        interface.draw_text(screen, "Breaking News", 40, 600, font)
        interface.draw_wrapped_text(screen, game.event.headline, 40, 640, small_font, 450, (230, 230, 230))

    interface.draw_text(screen, game.opposition.name, 40, 700, font)
    interface.draw_text(screen, game.oppositionAttackStr, 40, 740, small_font, (230, 230, 230))

    if game.electionNight:
        pygame.draw.rect(screen, (50, 50, 120), (30, 400, 450, 100), border_radius=10)
        interface.draw_text(screen, game.electionHeadline, 50, 440, mid_font)

    if game.isOver:
        pygame.draw.rect(screen, (120, 30, 30), (250, 250, 700, 180), border_radius=12)
        interface.draw_text(screen, "GAME OVER", 510, 290, font)
        interface.draw_wrapped_text(screen, game.game_over_reason, 320, 340, small_font, 550)

    pygame.display.flip()
    clock.tick(60)



pygame.quit()
sys.exit()
