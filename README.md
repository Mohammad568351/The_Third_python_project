# 🎲 Trading Game Simulation — Marble Betting Game

A Python command-line simulation of a marble betting game, where players 
wager gold on random draws from a weighted bag of marbles.

## How it works
- The bag contains 10 marbles: 6 green, 4 red (60% / 40% odds)
- Drawing a **green** marble wins the amount you bet
- Drawing a **red** marble loses the amount you bet
- Marbles are replaced after every round, so the odds stay constant
- You start with 1,000 gold and choose how many rounds to play
- The game ends early if your balance drops to half your starting amount

## Features
- Randomized weighted draws matching real marble odds
- Configurable number of rounds
- Bet amount validation (must be a positive number and can't exceed your current balance)
- Automatic stop-loss protection (game ends if you lose half your starting money)
- Round-by-round balance updates printed as you play
- Final summary comparing starting vs. final balance

## Planned / Upcoming
- Bonus marbles: a 10X "jackpot" black marble replacing one green, and a 5X 
  "loss" white marble replacing one red
