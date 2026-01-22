import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
import sys
from shot import Shot

def main():

	print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
	print(f"Screen width: {SCREEN_WIDTH}")
	print(f"Screen height: {SCREEN_HEIGHT}")

	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	Player.containers = (updatable, drawable)

	asteroids = pygame.sprite.Group()
	Asteroid.containers = (asteroids, updatable, drawable)

	AsteroidField.containers = (updatable)
	asteroid_field = AsteroidField()

	shots = pygame.sprite.Group()
	Shot.containers = (shots, drawable, updatable)

	ship = Player(
		SCREEN_WIDTH / 2,
		SCREEN_HEIGHT / 2)

	clock = pygame.time.Clock()
	dt = 0

	while True:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		
		screen.fill("black")
		
		updatable.update(dt)
	
		for asteroid in asteroids:
			for shot in shots:
				if asteroid.collides_with(shot):
					log_event("asteroid_shot")
					asteroid.split(), shot.kill()

		for asteroid in asteroids:
			if asteroid.collides_with(ship):
				log_event("player_hit")
				print("Game over")
				sys.exit()

		for drawn in drawable:
			drawn.draw(screen)
		pygame.display.flip()
		
		dt = clock.tick(60)/1000
    

if __name__ == "__main__":
	main()
