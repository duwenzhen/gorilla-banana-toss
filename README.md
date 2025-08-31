# 🦍 Gorilla's Banana Toss

A fun twist on the classic Arkanoid game! Play as a mischievous gorilla throwing banana peels at tourists in a zoo.

![Python](https://img.shields.io/badge/python-v3.11+-blue.svg)
![Pygame](https://img.shields.io/badge/pygame-v2.6.1-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 🎮 Game Description

Instead of breaking bricks with a ball, you're a gorilla tossing banana peels at different types of zoo tourists! Use your paddle (gorilla arms) to control the banana's angle and clear the tourists before they get too close.

## ✨ Features

- **🎨 Detailed Pixel Art**: Custom sprites for gorilla, banana peels, and diverse tourists
- **🌍 Zoo Environment**: Beautiful layered background with trees, sky, and fence
- **👥 Three Tourist Types**: 
  - Regular tourists with varied appearances
  - Photographers with cameras and hats
  - Tour guides with umbrellas
- **⚡ Realistic Physics**: Angle-based bouncing and collision detection
- **📈 Progressive Difficulty**: New rows spawn every 10s, tourists move closer every 5s
- **🎯 Strategic Gameplay**: Control bounce angles by hitting different parts of the paddle

## 🕹️ Controls

- **← →** Arrow Keys: Move the gorilla paddle
- **Space**: Launch banana peel
- **Close Window**: Quit game

## 🚀 Installation & Setup

### Prerequisites
- Python 3.11+
- Poetry (for dependency management)

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/gorilla-banana-toss.git
   cd gorilla-banana-toss
   ```

2. **Install dependencies**
   ```bash
   poetry install
   ```

3. **Run the game**
   ```bash
   python main.py
   ```

   Or with Poetry:
   ```bash
   poetry run python main.py
   ```

## 🎯 Game Mechanics

### Objective
Survive as long as possible by hitting tourists with banana peels before they reach your gorilla!

### Scoring
- 10 points per tourist hit
- Game over when tourists reach the gorilla or you run out of lives

### Strategy Tips
- Hit different parts of the paddle to control banana angle
- Aim for hard-to-reach tourists first
- Watch out for new rows spawning at the top!

## 🏗️ Project Structure

```
arkanoid/
├── game/
│   ├── engine.py        # Main game loop and logic
│   └── settings.py      # Game constants and configuration
├── entities/
│   ├── gorilla.py       # Player paddle with detailed sprite
│   ├── banana.py        # Banana peel projectile
│   └── tourist.py       # Tourist targets with 3 variations
├── systems/             # Reserved for future systems
├── assets/              # Reserved for game assets
└── utils/               # Reserved for utility functions
```

## 🛠️ Development

### Adding New Features

The codebase is modular and easy to extend:
- Add new tourist types in `entities/tourist.py`
- Modify game physics in `entities/banana.py`
- Adjust difficulty in `game/settings.py`
- Enhance graphics in sprite creation methods

### Running Tests
```bash
# Add test framework and run tests here when implemented
```

## 🐛 Known Issues

- None currently! Report issues on GitHub.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Inspired by the classic Arkanoid arcade game
- Built with Python and Pygame
- Created as a fun twist on retro gaming

## 📸 Screenshots

*Add screenshots here once you upload some!*

---

**Have fun throwing banana peels! 🍌🦍**