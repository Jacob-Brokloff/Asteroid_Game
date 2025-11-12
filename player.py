import pygame
from constants import PLAYER_RADIUS
from constants import PLAYER_TURN_SPEED
from constants import PLAYER_SPEED
from constants import SHOT_RADIUS
from constants import PLAYER_SHOOT_SPEED
from constants import PLAYER_SHOOT_COOLDOWN_SECONDS
from circleshape import CircleShape
from shot import Shot

class Player(CircleShape):
	def __init__(self, x, y):
		super().__init__(x, y, PLAYER_RADIUS)
		self.rotation = 0
		self.shot_cooldown_timer = 0
	def triangle(self):
		forward = pygame.Vector2(0, 1).rotate(self.rotation)
		right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
		a = self.position + forward * self.radius
		b = self.position - forward * self.radius - right
		c = self.position - forward * self.radius + right
		return [a, b, c]
	def draw(self, screen):
		pygame.draw.polygon(screen, "white", self.triangle(), width=2)
	def rotate(self, dt):
		self.rotation += PLAYER_TURN_SPEED * dt
	def update(self, dt):
		keys = pygame.key.get_pressed()
		self.shot_cooldown_timer -= dt
		if self.shot_cooldown_timer < 0:
			self.shot_cooldown_timer = 0
		if keys[pygame.K_a]:
			self.rotate(-dt)
		if keys[pygame.K_d]:
			self.rotate(dt)
		if keys[pygame.K_w]:
			self.move(dt, 1)
		if keys[pygame.K_s]:
			self.move(dt, -1)
		if keys[pygame.K_SPACE]:
			self.shoot()
	def move(self, dt, direction):
		forward = pygame.Vector2(0, 1).rotate(self.rotation)
		self.position += forward * PLAYER_SPEED * dt * direction
	def shoot(self):
		if self.shot_cooldown_timer > 0:
			return
		else:
			forward = pygame.Vector2(0, 1).rotate(self.rotation)
			shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
			self.shot_cooldown_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
			shot.velocity = forward * PLAYER_SHOOT_SPEED
