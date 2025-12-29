// app.js
// Tic Tac Toe core game logic and UI handling.
// Implements board state, player turn handling, win/draw detection, score tracking, and UI updates.

(() => {
  // ---------- State Variables ----------
  const board = Array(9).fill(null); // holds 'X', 'O', or null for each cell
  let currentPlayer = 'X';
  const scores = { X: 0, O: 0 };
  let gameActive = true; // flag to enable/disable board interaction

  // ---------- DOM References (queried once) ----------
  const cells = document.querySelectorAll('.cell');
  const turnIndicator = document.getElementById('turn-indicator');
  const resetButton = document.getElementById('reset-button');
  const playerXScoreEl = document.getElementById('playerX-score');
  const playerOScoreEl = document.getElementById('playerO-score');

  // ---------- Winning combinations ----------
  const WIN_COMBINATIONS = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6]
  ];

  // ---------- Helper Functions ----------
  function initGame() {
    // Reset board state
    for (let i = 0; i < board.length; i++) {
      board[i] = null;
    }
    // Clear UI cells
    cells.forEach(cell => {
      cell.textContent = '';
      cell.classList.remove('won');
    });
    // Reset player and UI
    currentPlayer = 'X';
    gameActive = true;
    updateTurnIndicator();
    // Ensure listeners are attached (in case they were removed)
    enableBoard();
  }

  function handleCellClick(event) {
    if (!gameActive) return;
    const cell = event.currentTarget;
    const index = parseInt(cell.dataset.index, 10);
    // Ignore click on already filled cell
    if (board[index]) return;
    // Update state
    board[index] = currentPlayer;
    cell.textContent = currentPlayer;
    // Check for win/draw
    if (checkResult(index)) {
      // Game over – result handled inside checkResult
      return;
    }
    // Switch player
    togglePlayer();
  }

  function togglePlayer() {
    currentPlayer = currentPlayer === 'X' ? 'O' : 'X';
    updateTurnIndicator();
  }

  function updateTurnIndicator(message) {
    if (message) {
      turnIndicator.textContent = message;
    } else {
      turnIndicator.textContent = `Player ${currentPlayer}'s turn`;
    }
    // Optional: color coding – X = blue, O = red
    turnIndicator.style.color = currentPlayer === 'X' ? '#2c3e50' : '#c0392b';
  }

  /**
   * Checks the board after a move at `lastIndex`.
   * Returns true if the game has ended (win or draw), otherwise false.
   */
  function checkResult(lastIndex) {
    // Determine if the last move created a winning combo
    const winningCombo = WIN_COMBINATIONS.find(combo =>
      combo.includes(lastIndex) &&
      combo.every(idx => board[idx] === currentPlayer)
    );
    if (winningCombo) {
      handleWin(winningCombo);
      return true;
    }
    // Draw detection – if no nulls remain
    if (board.every(cell => cell !== null)) {
      handleDraw();
      return true;
    }
    return false;
  }

  function handleWin(combo) {
    // Highlight winning cells
    combo.forEach(idx => {
      const cell = cells[idx];
      cell.classList.add('won');
    });
    // Update score
    scores[currentPlayer]++;
    updateScoreUI();
    // Show win message briefly (using turnIndicator)
    updateTurnIndicator(`Player ${currentPlayer} wins!`);
    // Disable further moves
    disableBoard();
  }

  function handleDraw() {
    updateTurnIndicator('Draw!');
    disableBoard();
  }

  function disableBoard() {
    gameActive = false;
    // Remove click listeners to be safe (optional, we just guard with gameActive)
    cells.forEach(cell => cell.removeEventListener('click', handleCellClick));
  }

  function enableBoard() {
    gameActive = true;
    // Ensure each cell has a click listener (avoid duplicate listeners)
    cells.forEach(cell => {
      cell.removeEventListener('click', handleCellClick); // clean any existing
      cell.addEventListener('click', handleCellClick);
    });
  }

  function resetGame() {
    // Reset board but keep scores
    initGame();
  }

  function updateScoreUI() {
    playerXScoreEl.textContent = `Player X: ${scores.X}`;
    playerOScoreEl.textContent = `Player O: ${scores.O}`;
  }

  // ---------- Event Listeners ----------
  if (resetButton) {
    resetButton.addEventListener('click', resetGame);
  }

  // Initialize the game once DOM is ready (script is deferred, but guard for safety)
  document.addEventListener('DOMContentLoaded', initGame);

  // ---------- Global Exposure (optional) ----------
  window.ticTacToe = {
    initGame,
    resetGame,
    board,
    scores,
    currentPlayer: () => currentPlayer,
    gameActive: () => gameActive
  };
})();
