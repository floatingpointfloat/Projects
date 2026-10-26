import sys
import random
import pygame

# ==========================================
# KONFIGURATION UND KONSTANTEN
# ==========================================

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (40, 40, 40)

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

PADDLE_WIDTH = 10
PADDLE_HEIGHT = 100
BALL_SIZE = 8

FPS = 60

PLAYER_SPEED = 7
AI_SPEED = 5.5

INITIAL_BALL_SPEED = 4
MAX_BALL_SPEED = 12


# ==========================================
# SPIELSTATUS & OBJEKTE
# ==========================================

class PongGame:
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode(
            (WINDOW_WIDTH, WINDOW_HEIGHT)
        )
        pygame.display.set_caption("Python Pong - Player vs AI")

        self.clock = pygame.time.Clock()

        # Spielobjekte erstellen
        self.reset_game_objects()

    def reset_game_objects(self):
        """Setzt die Positionen der Paddles und des Balls zurück."""

        # Spieler (links)
        self.player_x = 20

        # AI / Gegner (rechts)
        self.ai_x = WINDOW_WIDTH - 30

        # Spieler-Y-Position (mittig am Start)
        self.player_y = WINDOW_HEIGHT // 2 - PADDLE_HEIGHT // 2

        # AI-Y-Position (mittig am Start)
        self.ai_y = WINDOW_HEIGHT // 2 - PADDLE_HEIGHT // 2

        # Ballposition
        self.ball_x = WINDOW_WIDTH // 2
        self.ball_y = WINDOW_HEIGHT // 2

        # Geschwindigkeit
        self.ball_dx = INITIAL_BALL_SPEED * random.choice([-1, 1])
        self.ball_dy = random.choice(
            [-INITIAL_BALL_SPEED, INITIAL_BALL_SPEED]
        )

        # Punktestände
        self.player_score = 0
        self.ai_score = 0

    def reset_ball(self):
        """Setzt den Ball für einen neuen Punkt ins Zentrum zurück."""

        self.ball_x = WINDOW_WIDTH // 2
        self.ball_y = WINDOW_HEIGHT // 2

        # Geschwindigkeit leicht erhöhen (maximal MAX_BALL_SPEED)
        speed_mult = min(
            INITIAL_BALL_SPEED
            * (1 + max(0, self.player_score + self.ai_score) * 0.05),
            MAX_BALL_SPEED,
        )

        self.ball_dx = speed_mult * random.choice([-1, 1])
        self.ball_dy = speed_mult * random.choice([-1, 1])

    def update(self):
        """Aktualisiert Bewegung und Kollisionen."""

        # ------------------------------------------
        # PADDLES BEWEGEN
        # ------------------------------------------

        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            self.player_y -= PLAYER_SPEED

        if keys[pygame.K_s]:
            self.player_y += PLAYER_SPEED

        if keys[pygame.K_UP]:
            self.ai_y -= AI_SPEED

        if keys[pygame.K_DOWN]:
            self.ai_y += AI_SPEED

        # Spielerpositionen innerhalb des Bildes begrenzen
        self.player_y = max(
            0,
            min(WINDOW_HEIGHT - PADDLE_HEIGHT, self.player_y),
        )

        self.ai_y = max(
            0,
            min(WINDOW_HEIGHT - PADDLE_HEIGHT, self.ai_y),
        )

        # ------------------------------------------
        # BALL BEWEGEN
        # ------------------------------------------

        self.ball_x += self.ball_dx
        self.ball_y += self.ball_dy

        # ------------------------------------------
        # KOLLISIONEN MIT DEN WÄNDEN
        # ------------------------------------------

        if self.ball_x <= 0:
            # Linker Rand: Punkt für die AI
            self.ai_score += 1
            self.reset_ball()

        elif self.ball_x >= WINDOW_WIDTH:
            # Rechter Rand: Punkt für den Spieler
            self.player_score += 1
            self.reset_ball()

        # ------------------------------------------
        # PADDLE-KOLLISIONEN
        # ------------------------------------------

        def handle_paddle_hit(hit_paddle_x, hit_paddle_y):
            """
            Behandelt die Kollision mit einem Schläger.

            hit_paddle_x: X-Position des Schlägers
            hit_paddle_y: Y-Position des Schlägers
            """

            # Normalisierte Trefferposition
            # -1 = ganz oben, 0 = Mitte, 1 = ganz unten
            collide_y = (
                self.ball_y - hit_paddle_y
            ) / PADDLE_HEIGHT

            # Winkelberechnung:
            # Je weiter von der Mitte entfernt, desto steiler
            self.ball_dx = -abs(self.ball_dx) * (collide_y + 0.5)

            # Horizontale Geschwindigkeit begrenzen
            if self.ball_dx > MAX_BALL_SPEED:
                self.ball_dx = MAX_BALL_SPEED

            # Vertikale Geschwindigkeit bestimmen
            self.ball_dy = collide_y * MAX_BALL_SPEED

            # Ball aus dem Schläger herausbewegen,
            # um ein Einklemmen zu verhindern
            self.ball_x = hit_paddle_x - BALL_SIZE

        # ------------------------------------------
        # SPIELER-KOLLISION
        # ------------------------------------------

        if (
            self.ball_dx > 0
            and self.ball_x <= self.player_x + PADDLE_WIDTH
            and self.ball_y >= self.player_y
            and self.ball_y <= self.player_y + PADDLE_HEIGHT
        ):
            # Ball prallt vom Schläger ab
            handle_paddle_hit(self.player_x, self.player_y)

        # ------------------------------------------
        # AI-KOLLISION
        # ------------------------------------------

        if (
            self.ball_dx < 0
            and self.ball_x <= self.ai_x + PADDLE_WIDTH
            and self.ball_y >= self.ai_y
            and self.ball_y <= self.ai_y + PADDLE_HEIGHT
        ):
            # Ball prallt vom Schläger ab
            handle_paddle_hit(self.ai_x, self.ai_y)

    def draw(self):
        """Zeichnet alle Spielelemente auf den Bildschirm."""

        # Bildschirm schwarz übermalen
        self.screen.fill(BLACK)

        # Mittellinie zeichnen
        pygame.draw.aaline(
            self.screen,
            GRAY,
            [WINDOW_WIDTH // 2, 0],
            [WINDOW_WIDTH // 2, WINDOW_HEIGHT],
        )

        # Paddles erstellen
        player_rect = pygame.Rect(
            self.player_x,
            self.player_y,
            PADDLE_WIDTH,
            PADDLE_HEIGHT,
        )

        ai_rect = pygame.Rect(
            self.ai_x,
            self.ai_y,
            PADDLE_WIDTH,
            PADDLE_HEIGHT,
        )

        # Paddles zeichnen
        pygame.draw.rect(self.screen, WHITE, player_rect)
        pygame.draw.rect(self.screen, WHITE, ai_rect)

        # Ball zeichnen
        pygame.draw.circle(
            self.screen,
            WHITE,
            (int(self.ball_x), int(self.ball_y)),
            BALL_SIZE,
        )

        # Punktestand anzeigen
        score_font = pygame.font.Font(None, 74)

        score_text = f"{self.player_score} : {self.ai_score}"

        text_surface = score_font.render(
            score_text,
            True,
            WHITE,
        )

        text_rect = text_surface.get_rect(
            center=(
                WINDOW_WIDTH // 2,
                WINDOW_HEIGHT // 2,
            )
        )

        self.screen.blit(text_surface, text_rect)

        pygame.display.flip()

    def run(self):
        """Hauptspielschleife."""

        running = True

        while running:
            # Events abfragen
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            # Spiellogik aktualisieren
            self.update()

            # Alles zeichnen
            self.draw()

            # Framerate begrenzen
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()


# ==========================================
# START
# ==========================================

if __name__ == "__main__":
    game = PongGame()
    game.run()