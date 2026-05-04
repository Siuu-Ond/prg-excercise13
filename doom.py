import pygame
import math
import random

# Konfigurace
RES = WIDTH, HEIGHT = 1200, 800
HALF_WIDTH = WIDTH // 2
HALF_HEIGHT = HEIGHT // 2
FPS = 60

# HUD Konfigurace
HUD_HEIGHT = 100
GAME_HEIGHT = HEIGHT - HUD_HEIGHT

PLAYER_POS = 2.0, 2.0
PLAYER_ANGLE = 0
PLAYER_SPEED = 0.06
PLAYER_ROT_SPEED = 0.03
PLAYER_MAX_HEALTH = 100

FOV = math.pi / 3
HALF_FOV = FOV / 2
NUM_RAYS = WIDTH // 4 # Optimalizace pro výkon s texturami
DELTA_ANGLE = FOV / NUM_RAYS
MAX_DEPTH = 30

SCREEN_DIST = HALF_WIDTH / math.tan(HALF_FOV)
SCALE = WIDTH // NUM_RAYS

TEXTURE_SIZE = 256

# Mapa (1-3 = různé typy zdí, 0 = prázdno)
_ = 0
MAP = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, _, _, _, _, _, 1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
    [1, _, _, 1, 1, _, 1, _, 2, 2, 2, 2, 2, _, _, _, 3, 3, 3, 3, 3, _, _, _, _, _, _, _, _, 1],
    [1, _, _, 1, _, _, 1, _, 2, _, _, _, 2, _, _, _, 3, _, _, _, 3, _, _, 2, 2, 2, _, _, _, 1],
    [1, _, _, 1, _, _, _, _, 2, _, _, _, 2, _, _, _, 3, _, _, _, 3, _, _, 2, _, 2, _, _, _, 1],
    [1, _, _, 1, 1, 1, 1, _, 2, 2, _, 2, 2, _, _, _, 3, 3, _, 3, 3, _, _, 2, _, 2, _, _, _, 1],
    [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 2, _, 2, _, _, _, 1],
    [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 2, 2, 2, _, _, _, 1],
    [1, 1, 1, 1, _, 1, 1, 1, 1, 1, 1, 1, _, 1, 1, 1, 1, 1, 1, 1, 1, 1, _, _, _, _, _, _, _, 1],
    [1, _, _, _, _, _, _, _, _, _, _, 1, _, 1, _, _, _, _, _, _, _, 1, _, _, _, _, _, _, _, 1],
    [1, _, 2, 2, 2, 2, 2, _, _, _, _, 1, _, 1, _, _, _, _, _, _, _, 1, _, _, 1, 1, 1, 1, 1, 1],
    [1, _, 2, _, _, _, 2, _, _, _, _, 1, _, _, _, _, _, _, _, _, _, 1, _, _, 1, _, _, _, _, 1],
    [1, _, 2, _, _, _, 2, _, _, _, _, 1, _, _, _, _, 3, 3, 3, _, _, 1, _, _, 1, _, _, _, _, 1],
    [1, _, 2, 2, _, 2, 2, _, _, _, _, 1, 1, 1, 1, _, 3, _, 3, _, _, 1, _, _, 1, _, _, _, _, 1],
    [1, _, _, _, _, _, _, _, _, _, _, _, _, _, 1, _, 3, _, 3, _, _, 1, _, _, 1, 1, 1, _, 1, 1],
    [1, _, _, _, _, _, _, _, _, _, _, _, _, _, 1, _, 3, 3, 3, _, _, 1, _, _, _, _, _, _, _, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, _, 1, 1, 1, 1, _, _, _, _, _, _, 1, 1, 1, 1, 1, 1, _, _, 1],
    [1, _, _, _, _, _, _, _, _, 1, _, 1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1, _, _, 1],
    [1, _, 3, 3, 3, 3, 3, _, _, 1, _, 1, _, 2, 2, 2, 2, 2, 2, 2, _, _, _, _, _, _, 1, _, _, 1],
    [1, _, 3, _, _, _, 3, _, _, 1, _, 1, _, 2, _, _, _, _, _, 2, _, _, 3, 3, 3, _, 1, _, _, 1],
    [1, _, 3, _, _, _, 3, _, _, _, _, _, _, 2, _, _, _, _, _, 2, _, _, 3, _, 3, _, 1, _, _, 1],
    [1, _, 3, 3, _, 3, 3, _, _, 1, _, 1, _, 2, _, _, _, _, _, 2, _, _, 3, 3, 3, _, 1, _, _, 1],
    [1, _, _, _, _, _, _, _, _, 1, _, 1, _, 2, 2, 2, _, 2, 2, 2, _, _, _, _, _, _, 1, _, _, 1],
    [1, _, _, _, _, _, _, _, _, 1, _, 1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1, _, _, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, _, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
    [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
    [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
    [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]

WORLD_MAP = {}
for j, row in enumerate(MAP):
    for i, value in enumerate(row):
        if value:
            WORLD_MAP[(i, j)] = value

class TextureGenerator:
    @staticmethod
    def get_textures():
        textures = {}
        # 1: Cihlová zeď
        tex1 = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE))
        tex1.fill((100, 30, 30))
        for _ in range(2000):
            x, y = random.randint(0, TEXTURE_SIZE-1), random.randint(0, TEXTURE_SIZE-1)
            tex1.set_at((x, y), (80 + random.randint(0, 40), 20, 20))
        for i in range(0, TEXTURE_SIZE, 32):
            pygame.draw.line(tex1, (50, 50, 50), (0, i), (TEXTURE_SIZE, i), 2)
        for i in range(0, TEXTURE_SIZE, 64):
            for j in range(0, TEXTURE_SIZE, 32):
                offset = 32 if (j // 32) % 2 == 1 else 0
                pygame.draw.line(tex1, (50, 50, 50), (i + offset, j), (i + offset, j + 32), 2)
        textures[1] = tex1

        # 2: Kamenná zeď
        tex2 = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE))
        tex2.fill((80, 80, 80))
        for _ in range(5000):
            c = random.randint(60, 100)
            tex2.set_at((random.randint(0, 255), random.randint(0, 255)), (c, c, c))
        for _ in range(10):
            x, y = random.randint(0, 255), random.randint(0, 255)
            pygame.draw.circle(tex2, (60, 60, 60), (x, y), random.randint(10, 40))
        textures[2] = tex2

        # 3: Kovové panely
        tex3 = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE))
        tex3.fill((50, 55, 60))
        pygame.draw.rect(tex3, (40, 40, 45), (0, 0, TEXTURE_SIZE, TEXTURE_SIZE), 10)
        for i in [20, TEXTURE_SIZE - 20]:
            for j in [20, TEXTURE_SIZE - 20]:
                pygame.draw.circle(tex3, (30, 30, 30), (i, j), 5)
        textures[3] = tex3
        
        return textures

class Player:
    def __init__(self, game):
        self.game = game
        self.x, self.y = PLAYER_POS
        self.angle = PLAYER_ANGLE
        self.health = PLAYER_MAX_HEALTH
        self.shot = False
        self.weapon_index = 0
        self.weapon_sway = 0
        self.weapon_recoil = 0
        self.moving = False

    def movement(self):
        self.moving = False
        sin_a = math.sin(self.angle)
        cos_a = math.cos(self.angle)
        dx, dy = 0, 0
        speed = PLAYER_SPEED
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            dx += speed * cos_a
            dy += speed * sin_a
            self.moving = True
        if keys[pygame.K_s]:
            dx -= speed * cos_a
            dy -= speed * sin_a
            self.moving = True
        if keys[pygame.K_a]:
            dx += speed * sin_a
            dy -= speed * cos_a
            self.moving = True
        if keys[pygame.K_d]:
            dx -= speed * sin_a
            dy += speed * cos_a
            self.moving = True

        self.check_wall_collision(dx, dy)

        mx, my = pygame.mouse.get_rel()
        self.angle += mx * PLAYER_ROT_SPEED * 0.15

        if keys[pygame.K_LEFT]:
            self.angle -= PLAYER_ROT_SPEED
        if keys[pygame.K_RIGHT]:
            self.angle += PLAYER_ROT_SPEED
        self.angle %= math.tau

    def check_wall_collision(self, dx, dy):
        padding = 0.2
        if (int(self.x + dx + (padding if dx > 0 else -padding)), int(self.y)) not in WORLD_MAP:
            self.x += dx
        if (int(self.x), int(self.y + dy + (padding if dy > 0 else -padding))) not in WORLD_MAP:
            self.y += dy

    def draw(self):
        # Weapon sway calculation
        sway_x = 0
        sway_y = 0
        if self.moving:
            self.weapon_sway += 0.2
            sway_x = math.sin(self.weapon_sway) * 20
            sway_y = abs(math.cos(self.weapon_sway)) * 15
        
        if self.weapon_recoil > 0:
            self.weapon_recoil -= 1.5
            sway_y -= self.weapon_recoil * 8

        # Render Weapon
        weapon_color = (100, 100, 110) if self.weapon_index == 0 else (60, 60, 70)
        w_width = 140 if self.weapon_index == 0 else 220
        w_height = 300
        
        # Draw Weapon (Procedural)
        rect = (HALF_WIDTH - w_width // 2 + sway_x, HEIGHT - w_height + sway_y, w_width, w_height)
        pygame.draw.rect(self.game.screen, weapon_color, rect)
        pygame.draw.rect(self.game.screen, (20, 20, 20), rect, 6) # Outline
        
        # Muzzle flash
        if self.shot:
            flash_size = random.randint(50, 100)
            pygame.draw.circle(self.game.screen, (255, 255, 100), (HALF_WIDTH + sway_x, HEIGHT - w_height + sway_y), flash_size)

        # HUD - Retro Style
        pygame.draw.rect(self.game.screen, (40, 40, 45), (0, GAME_HEIGHT, WIDTH, HUD_HEIGHT))
        pygame.draw.line(self.game.screen, (80, 80, 90), (0, GAME_HEIGHT), (WIDTH, GAME_HEIGHT), 8)
        
        # Health Display
        health_rect = (40, GAME_HEIGHT + 20, 250, 60)
        pygame.draw.rect(self.game.screen, (20, 20, 20), health_rect)
        pygame.draw.rect(self.game.screen, (180, 0, 0), (45, GAME_HEIGHT + 25, 2.4 * max(0, self.health), 50))
        health_text = self.game.font.render(f'HEALTH: {int(self.health)}', True, 'white')
        self.game.screen.blit(health_text, (60, GAME_HEIGHT + 25))
        
        # Weapon / Status
        weapon_name = "PISTOL" if self.weapon_index == 0 else "SHOTGUN"
        weapon_text = self.game.font.render(weapon_name, True, (200, 200, 0))
        self.game.screen.blit(weapon_text, (WIDTH - 300, GAME_HEIGHT + 25))

        # Crosshair
        pygame.draw.circle(self.game.screen, (0, 255, 0), (HALF_WIDTH, HALF_HEIGHT), 5, 1)

    def update(self):
        self.movement()

class Monster:
    def __init__(self, game, pos, type='zombie'):
        self.game = game
        self.x, self.y = pos
        self.type = type
        if type == 'zombie':
            self.health = 40
            self.speed = 0.025
            self.color = (40, 140, 40)
            self.size = 0.5
            self.damage = 0.6
        else: # cacodemon
            self.health = 120
            self.speed = 0.02
            self.color = (200, 30, 30)
            self.size = 0.85
            self.damage = 1.2

        self.alive = True
        self.ray_cast_value = False
        self.dist = 0
        self.bob = random.random() * math.tau

    def update(self):
        if not self.alive: return
        self.bob += 0.15
        self.check_hit()
        self.move()

    def check_hit(self):
        if self.game.player.shot and self.ray_cast_value:
            dx = self.x - self.game.player.x
            dy = self.y - self.game.player.y
            angle_to_monster = math.atan2(dy, dx)
            delta_angle = angle_to_monster - self.game.player.angle
            if delta_angle > math.pi: delta_angle -= math.tau
            if delta_angle < -math.pi: delta_angle += math.tau

            if abs(delta_angle) < 0.12:
                damage = 15 if self.game.player.weapon_index == 0 else 60
                self.health -= damage
                if self.health <= 0: self.alive = False

    def move(self):
        dx = self.game.player.x - self.x
        dy = self.game.player.y - self.y
        self.dist = math.hypot(dx, dy)
        
        if self.dist < 18:
            if self.dist > 0.7:
                self.x += dx / self.dist * self.speed
                self.y += dy / self.dist * self.speed
            else:
                self.game.player.health -= self.damage

class Raycasting:
    def __init__(self, game):
        self.game = game
        self.textures = TextureGenerator.get_textures()

    def ray_cast(self):
        self.ray_casting_result = []
        ox, oy = self.game.player.x, self.game.player.y
        cur_angle = self.game.player.angle - HALF_FOV

        for ray in range(NUM_RAYS):
            sin_a = math.sin(cur_angle)
            cos_a = math.cos(cur_angle)

            # Horizontály
            y_hor, dy = (int(oy) + 1, 1) if sin_a > 0 else (int(oy) - 1e-6, -1)
            depth_hor = (y_hor - oy) / sin_a
            x_hor = ox + depth_hor * cos_a
            delta_depth = dy / sin_a
            dx = delta_depth * cos_a

            tex_hor = 1
            for i in range(MAX_DEPTH):
                tile_hor = int(x_hor), int(y_hor)
                if tile_hor in WORLD_MAP:
                    tex_hor = WORLD_MAP[tile_hor]
                    break
                x_hor += dx
                y_hor += dy
                depth_hor += delta_depth

            # Vertikály
            x_vert, dx = (int(ox) + 1, 1) if cos_a > 0 else (int(ox) - 1e-6, -1)
            depth_vert = (x_vert - ox) / cos_a
            y_vert = oy + depth_vert * sin_a
            delta_depth = dx / cos_a
            dy = delta_depth * sin_a

            tex_vert = 1
            for i in range(MAX_DEPTH):
                tile_vert = int(x_vert), int(y_vert)
                if tile_vert in WORLD_MAP:
                    tex_vert = WORLD_MAP[tile_vert]
                    break
                x_vert += dx
                y_vert += dy
                depth_vert += delta_depth

            # Výběr nejkratší hloubky a textury
            if depth_vert < depth_hor:
                depth, texture_id = depth_vert, tex_vert
                offset = y_vert % 1
            else:
                depth, texture_id = depth_hor, tex_hor
                offset = x_hor % 1

            depth *= math.cos(self.game.player.angle - cur_angle)
            self.ray_casting_result.append(depth)

            # Vykreslení texturované stěny
            proj_height = SCREEN_DIST / (depth + 0.0001)
            
            if texture_id in self.textures:
                texture = self.textures[texture_id]
                column = int(offset * (TEXTURE_SIZE - SCALE))
                wall_column = texture.subsurface(column, 0, 1, TEXTURE_SIZE)
                wall_column = pygame.transform.scale(wall_column, (SCALE, int(proj_height)))
                
                # Stínování podle vzdálenosti
                shade = min(255, 255 / (1 + depth * depth * 0.015))
                wall_column.fill((shade, shade, shade), special_flags=pygame.BLEND_RGB_MULT)
                
                self.game.screen.blit(wall_column, (ray * SCALE, HALF_HEIGHT - proj_height // 2))

            cur_angle += DELTA_ANGLE

    def draw_monsters(self):
        monsters = [m for m in self.game.monsters if m.alive]
        monsters.sort(key=lambda m: m.dist, reverse=True)

        for m in monsters:
            dx = m.x - self.game.player.x
            dy = m.y - self.game.player.y
            theta = math.atan2(dy, dx)
            delta = theta - self.game.player.angle
            if dx > 0 and self.game.player.angle > math.pi: delta += math.tau
            if dx < 0 and self.game.player.angle < math.pi: delta -= math.tau
            
            delta_rays = delta / DELTA_ANGLE
            screen_x = (HALF_WIDTH // SCALE + delta_rays) * SCALE

            dist = math.hypot(dx, dy)
            norm_dist = dist * math.cos(delta)
            
            if 0 < norm_dist < MAX_DEPTH:
                ray_idx = int(screen_x // SCALE)
                if 0 <= ray_idx < NUM_RAYS:
                    if self.ray_casting_result[ray_idx] > norm_dist:
                        proj_height = SCREEN_DIST / (norm_dist + 0.0001) * m.size
                        m.ray_cast_value = abs(delta) < 0.22
                        
                        # Animace - pohupování monstra
                        bob_offset = math.sin(m.bob) * 25 * (m.size / norm_dist)
                        
                        # Kreslení monstra (procedurální sprite)
                        m_rect = (screen_x - proj_height // 2, HALF_HEIGHT - proj_height // 2 + bob_offset, proj_height, proj_height)
                        pygame.draw.ellipse(self.game.screen, m.color, m_rect)
                        pygame.draw.ellipse(self.game.screen, (10, 10, 10), m_rect, 3)
                        
                        # Oči
                        eye_size = proj_height / 5
                        eye_y = HALF_HEIGHT - proj_height / 10 + bob_offset
                        pygame.draw.circle(self.game.screen, (255, 255, 255), (screen_x - proj_height/4, eye_y), eye_size)
                        pygame.draw.circle(self.game.screen, (255, 255, 255), (screen_x + proj_height/4, eye_y), eye_size)
                        pygame.draw.circle(self.game.screen, (0, 0, 0), (screen_x - proj_height/4, eye_y), eye_size/2)
                        pygame.draw.circle(self.game.screen, (0, 0, 0), (screen_x + proj_height/4, eye_y), eye_size/2)

class Game:
    def __init__(self):
        pygame.init()
        pygame.mouse.set_visible(False)
        pygame.event.set_grab(True)
        self.screen = pygame.display.set_mode(RES)
        self.clock = pygame.time.Clock()
        # Zkusíme použít Impact pro retro look, jinak default
        try:
            self.font = pygame.font.SysFont('Impact', 50)
        except:
            self.font = pygame.font.SysFont('Arial', 50, bold=True)
            
        self.new_game()

    def new_game(self):
        self.player = Player(self)
        self.raycasting = Raycasting(self)
        self.monsters = []
        # Spawnutí 30 monster
        for _ in range(30):
            while True:
                pos = random.randint(1, 28), random.randint(1, 28)
                if pos not in WORLD_MAP and math.hypot(pos[0]-2, pos[1]-2) > 4:
                    self.monsters.append(Monster(self, (pos[0]+0.5, pos[1]+0.5), random.choice(['zombie', 'cacodemon'])))
                    break

    def update(self):
        self.player.update()
        for monster in self.monsters:
            monster.update()
        if not any(m.alive for m in self.monsters): self.victory()
        if self.player.health <= 0: self.game_over()
        pygame.display.set_caption(f'RETRO DOOM - FPS: {self.clock.get_fps() :.0f}')

    def draw(self):
        # Ceiling & Floor
        self.screen.fill((15, 15, 15)) # Tmavý strop
        pygame.draw.rect(self.screen, (35, 30, 25), (0, HALF_HEIGHT, WIDTH, HALF_HEIGHT)) # Podlaha
        
        self.raycasting.ray_cast()
        self.raycasting.draw_monsters()
        self.player.draw()
        pygame.display.flip()

    def check_events(self):
        self.player.shot = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.player.shot = True
                self.player.weapon_recoil = 12
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1: self.player.weapon_index = 0
                if event.key == pygame.K_2: self.player.weapon_index = 1

    def run(self):
        while True:
            self.check_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

    def game_over(self):
        self.screen.fill('black')
        text = self.font.render('GAME OVER - YOU DIED', True, 'red')
        restart_text = self.font.render('Press R to Restart', True, 'white')
        self.screen.blit(text, (WIDTH // 2 - 250, HEIGHT // 2 - 100))
        self.screen.blit(restart_text, (WIDTH // 2 - 200, HEIGHT // 2 + 20))
        pygame.display.flip()
        self.wait_for_restart()

    def victory(self):
        self.screen.fill('black')
        text = self.font.render('VICTORY! HELL PURGED', True, 'green')
        restart_text = self.font.render('Press R to Play Again', True, 'white')
        self.screen.blit(text, (WIDTH // 2 - 250, HEIGHT // 2 - 100))
        self.screen.blit(restart_text, (WIDTH // 2 - 200, HEIGHT // 2 + 20))
        pygame.display.flip()
        self.wait_for_restart()

    def wait_for_restart(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    self.new_game()
                    return

if __name__ == '__main__':
    game = Game()
    game.run()
