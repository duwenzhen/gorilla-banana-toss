# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

"Gorilla's Banana Toss" - An Arkanoid-style game where a gorilla throws banana peels at tourists in a zoo. Built with Python and Pygame.

## Development Commands

### Environment Setup
```bash
poetry install    # Install dependencies (pygame)
poetry shell      # Activate virtual environment
```

### Running the Game
```bash
python main.py                   # Run the game
poetry run python main.py       # Alternative using poetry
```

### Development Tasks
```bash
poetry add <package>              # Add new dependency
poetry add --group dev <package>  # Add development dependency
poetry remove <package>           # Remove dependency
```

## Game Controls

- **Left/Right Arrow Keys**: Move the gorilla paddle
- **Spacebar**: Launch banana peel (when not active)
- **Close Window**: Quit the game

## Project Structure

```
arkanoid/
├── game/
│   ├── engine.py        # Main game loop and logic
│   └── settings.py      # Game constants and configuration
├── entities/
│   ├── gorilla.py       # Player paddle (gorilla)
│   ├── banana.py        # Ball/projectile (banana peel)
│   └── tourist.py       # Target blocks (tourists)
├── systems/             # Reserved for future systems
├── assets/              # Reserved for game assets
└── utils/               # Reserved for utility functions
```

## Game Architecture

- **Game Engine**: Main loop handles events, updates, and rendering
- **Entity System**: Sprite-based entities using pygame.sprite.Sprite with detailed textures
- **Physics**: Realistic collision detection and angle-based bouncing mechanics
- **Scoring**: Points awarded for hitting tourists (10 points each)
- **Lives System**: Player starts with 3 lives, loses one when banana falls off screen
- **Progressive Difficulty**: New tourist rows spawn every 10s, all tourists move down every 5s

## Visual Features

- **Detailed Sprites**: Hand-drawn pixel art style sprites for all entities
- **Gorilla**: Brown gorilla with face, hands, and body details
- **Banana**: Realistic banana peel with curved segments and texture
- **Tourists**: Three types with unique appearances:
  - Regular tourists with different hair colors and skin tones
  - Photographers with hats and cameras
  - Tour guides with umbrellas
- **Zoo Environment**: Sky gradient, trees, grass ground, and fence
- **Dynamic Background**: Layered zoo scene with depth

## Game Mechanics

- **Angle Physics**: Banana bounce angle depends on paddle hit position
- **Realistic Collisions**: Side vs top/bottom collision detection
- **Energy Conservation**: Maintains minimum speeds to prevent stuck balls
- **Escalating Challenge**: Tourists get closer over time, game over if they reach gorilla

## Dependencies

- pygame ^2.6.1 - Main game engine and graphics library