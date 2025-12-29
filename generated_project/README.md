# Tic Tac Toe Web App

[![HTML5](https://img.shields.io/badge/HTML5-%23E34F26.svg?logo=html5&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/Guide/HTML/HTML5)
[![CSS3](https://img.shields.io/badge/CSS3-%231572B6.svg?logo=css3&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/CSS)
[![JavaScript](https://img.shields.io/badge/JavaScript-%23F7DF1E.svg?logo=javascript&logoColor=black)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)

---

## Description

**Tic Tac Toe** is a lightweight, client‑side implementation of the classic 3‑by‑3 grid game. Built with vanilla HTML, CSS, and JavaScript, it demonstrates clean separation of concerns:

- **HTML** (`index.html`) provides the markup and semantic roles for the board and controls.
- **CSS** (`styles.css`) handles layout, theming via CSS variables, and visual feedback for wins.
- **JavaScript** (`app.js`) contains the core game logic, UI updates, score tracking, and exposes a small public API (`window.ticTacToe`).

The app runs entirely in the browser – no server or build step is required.

---

## Demo

![Tic Tac Toe Demo](demo-screenshot.png)

*Replace the placeholder above with an actual screenshot of the running game.*

---

## Tech Stack

- **HTML5** – semantic structure and accessibility attributes.
- **CSS3** – Grid layout, CSS variables for easy theming, and simple animations.
- **JavaScript (ES6)** – game state management, DOM manipulation, and a public API.

---

## Features

- 3 × 3 board rendered with clickable buttons.
- Turn indicator that updates after each move.
- Win detection for all eight possible winning combinations.
- Draw detection when the board is full without a winner.
- Scoreboard that persists across rounds (players X and O).
- Reset button to start a new round while keeping scores.
- Visual highlight of the winning line.
- Public API (`window.ticTacToe`) exposing helper methods for testing or extensions.
- CSS variables (`--bg-color`, `--x-color`, `--o-color`, etc.) that can be tweaked for custom themes.

---

## Installation / Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/tic-tac-toe.git
   cd tic-tac-toe
   ```
2. **Open the app** – simply open `index.html` in any modern browser (Chrome, Firefox, Edge, Safari). No server or build step is required.

---

## Usage

1. **Play** – Click on an empty cell to place your mark (X starts first). The turn indicator below the scoreboard shows whose turn it is.
2. **Win / Draw** – When a player aligns three marks horizontally, vertically, or diagonally, the winning cells are highlighted, the scoreboard updates, and a message appears in the turn indicator. If all cells are filled without a winner, the indicator shows “Draw!”.
3. **Reset** – Click the **Reset Game** button to clear the board and start a new round while preserving the current scores.
4. **Score Tracking** – The scoreboard at the top continuously displays the number of rounds won by each player.

---

## File Structure

| File | Description |
|------|-------------|
| `index.html` | Markup for the game board, scoreboard, turn indicator, and reset button. Uses semantic ARIA roles for accessibility. |
| `styles.css` | Layout with CSS Grid, theming via CSS variables, and visual styles for cells, win highlights, and responsive behavior. |
| `app.js` | Core game logic: board state, player turns, win/draw detection, score handling, UI updates, and the public `window.ticTacToe` API. |
| `README.md` | This documentation file. |

---

## Development Notes

- **Public API** – `app.js` attaches an object to `window.ticTacToe` exposing:
  ```js
  window.ticTacToe = {
    initGame,          // (re)initialises the board
    resetGame,         // clears the board, keeps scores
    board,             // current board array (read‑only)
    scores,            // score object { X: n, O: n }
    currentPlayer: () => currentPlayer,
    gameActive: () => gameActive
  };
  ```
  This can be used for automated testing or to build extensions.

- **Theming** – The stylesheet defines several CSS variables at the `:root` level (e.g., `--bg-color`, `--cell-bg`, `--x-color`, `--o-color`). Changing their values updates the entire look of the app without touching the HTML or JavaScript.

- **Accessibility** – Each cell is a `<button>` with `role="gridcell"` and a `data-index` attribute, making keyboard navigation straightforward. The turn indicator updates its text content, which screen readers will announce.

---

## License

*Add appropriate license information here.*
