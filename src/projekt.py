#Wzorce projektowe:
#fabryka klas
#dyspozytor - dokolizji
#dekorator

#Kod 800 - kilka k linii

#klasy + zaleznosci miedzy klasami z wzorcem uzytym do relacji miedzy klasami

#commit -> nowy plik  -> commit and push

#przejrzec sobie na czym polega ten git hub - on jakos przez terminala to ogarnia

#galaz master - pozwala na rozwoj nowych fragmentow kodu
#przelaczanie sie miedzy galeziami w pycharmie - latwe g

import pygame
import random
import sys

# --- KONFIGURACJA GRY ---
WIDTH, HEIGHT = 800, 600
FPS = 60
j
# Kolory (RGB)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)


# --- KLASY OBIEKTÓW ---

class PacMan:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 20
        self.speed = 5
        self.score = 0

    def update(self, keys):
        # 1. LOGIKA: Ruch na podstawie wciśniętych klawiszy
        if keys[pygame.K_LEFT] and self.x - self.radius > 0:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] and self.x + self.radius < WIDTH:
            self.x += self.speed
        if keys[pygame.K_UP] and self.y - self.radius > 0:
            self.y -= self.speed
        if keys[pygame.K_DOWN] and self.y + self.radius < HEIGHT:
            self.y += self.speed

    def draw(self, screen):
        # 2. RYSOWANIE: Rysujemy żółte koło
        pygame.draw.circle(screen, YELLOW, (self.x, self.y), self.radius)


class Dot:
    def __init__(self):
        # Kulki pojawiają się w losowych miejscach
        self.x = random.randint(30, WIDTH - 30)
        self.y = random.randint(30, HEIGHT - 30)
        self.radius = 5

    def draw(self, screen):
        pygame.draw.circle(screen, WHITE, (self.x, self.y), self.radius)


class Ghost:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 20
        self.speed = 3
        # Losowy początkowy kierunek (-1, 0 lub 1)
        self.dir_x = random.choice([-1, 1])
        self.dir_y = random.choice([-1, 1])

    def update(self):
        # 1. LOGIKA: Proste odbijanie się od ścian
        self.x += self.speed * self.dir_x
        self.y += self.speed * self.dir_y

        if self.x - self.radius <= 0 or self.x + self.radius >= WIDTH:
            self.dir_x *= -1  # Zmień kierunek X
        if self.y - self.radius <= 0 or self.y + self.radius >= HEIGHT:
            self.dir_y *= -1  # Zmień kierunek Y

    def draw(self, screen):
        # 2. RYSOWANIE: Czerwony duch
        pygame.draw.circle(screen, RED, (self.x, self.y), self.radius)


# --- SILNIK GRY (GAME LOOP) ---

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("OOP Pac-Man MVP")
    clock = pygame.time.Clock()  # Do kontrolowania FPS

    # Inicjalizacja obiektów z naszych klas
    player = PacMan(WIDTH // 2, HEIGHT // 2)
    ghosts = [Ghost(100, 100), Ghost(700, 500)]
    dots = [Dot() for _ in range(20)]  # Tworzymy 20 kulek

    font = pygame.font.SysFont(None, 36)
    running = True

    # --- GŁÓWNA PĘTLA GRY ---
    while running:
        # 1. WEJŚCIE (Sprawdzanie zdarzeń)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()

        # 2. UPDATE (Aktualizacja logiki)
        player.update(keys)

        for ghost in ghosts:
            ghost.update()

        # Sprawdzanie kolizji: Pac-Man zjada kulki
        dots_to_keep = []
        for dot in dots:
            # Proste sprawdzanie odległości (kolizja kół)
            distance = ((player.x - dot.x) ** 2 + (player.y - dot.y) ** 2) ** 0.5
            if distance < player.radius + dot.radius:
                player.score += 10  # Zjedzono kulkę
            else:
                dots_to_keep.append(dot)
        dots = dots_to_keep  # Zostawiamy tylko niezjedzone kulki

        # Dodajemy nowe kulki, gdy wszystkie znikną
        if not dots:
            dots = [Dot() for _ in range(20)]
            # Zwiększamy poziom trudności przyspieszając duchy
            for ghost in ghosts:
                ghost.speed += 1

        # Sprawdzanie kolizji: Pac-Man dotyka ducha (Koniec gry)
        for ghost in ghosts:
            distance = ((player.x - ghost.x) ** 2 + (player.y - ghost.y) ** 2) ** 0.5
            if distance < player.radius + ghost.radius:
                print(f"Koniec gry! Twój wynik: {player.score}")
                running = False

        # 3. RYSOWANIE (Renderowanie klatki)
        screen.fill(BLACK)  # Czyścimy ekran na czarno

        # Rysowanie wszystkich elementów z list
        for dot in dots:
            dot.draw(screen)
        for ghost in ghosts:
            ghost.draw(screen)

        player.draw(screen)  # Rysujemy gracza

        # Rysowanie wyniku na ekranie
        score_text = font.render(f"Wynik: {player.score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        # Pokaż narysowaną klatkę na ekranie
        pygame.display.flip()

        # Czekaj, aby utrzymać 60 FPS
        clock.tick(FPS)

    pygame.quit()h
    sys.exit()


# Uruchomienie gry
if __name__ == "__main__":
    main()