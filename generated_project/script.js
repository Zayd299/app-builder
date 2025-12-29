// script.js
// Simple Calculator implementation using an IIFE and a Calculator class.
// This script attaches UI event listeners, handles keyboard input,
// and updates the display accordingly.

(() => {
  /**
   * Calculator class encapsulates the core logic and state.
   * It can be instantiated once and used by the UI.
   */
  class Calculator {
    constructor(displayElement) {
      // State variables
      this.currentOperand = '';
      this.previousOperand = '';
      this.operation = null;

      // DOM reference for the display
      this.displayElement = displayElement;

      // Bind UI event handlers
      this._initButtonListeners();
      this._initKeyboardListener();

      // Initial render
      this.updateDisplay();
    }

    /** Update the calculator screen */
    updateDisplay() {
      // If an error state is stored, show it directly.
      if (this.currentOperand === 'Error') {
        this.displayElement.textContent = 'Error';
        return;
      }

      // Show the current operand if present, otherwise show 0.
      const text = this.currentOperand || this.previousOperand || '0';
      this.displayElement.textContent = text;
    }

    /** Append a digit or decimal point to the current operand */
    appendNumber(number) {
      if (this.currentOperand === 'Error') {
        // Reset after an error if user starts typing a new number.
        this.currentOperand = '';
      }

      // Prevent multiple leading zeros (e.g., "00") unless after a decimal.
      if (number === '0' && this.currentOperand === '0') return;

      // Prevent more than one decimal point.
      if (number === '.' && this.currentOperand.includes('.')) return;

      // Allow a leading '-' for negative numbers via the ± button or keyboard.
      if (number === '-' && this.currentOperand === '') {
        this.currentOperand = '-';
        return;
      }

      this.currentOperand = `${this.currentOperand}${number}`;
    }

    /** Choose an operation (+, -, *, /, etc.) */
    chooseOperation(op) {
      if (this.currentOperand === '' && this.previousOperand === '') return; // nothing to operate on

      // If there is already a previous operand and an operation, compute first.
      if (this.previousOperand !== '' && this.currentOperand !== '') {
        this.compute();
      }

      // Move current to previous if present.
      if (this.currentOperand !== '') {
        this.previousOperand = this.currentOperand;
        this.currentOperand = '';
      }

      // Store the selected operation.
      this.operation = op;
    }

    /** Perform the calculation */
    compute() {
      const prev = parseFloat(this.previousOperand);
      const current = parseFloat(this.currentOperand);

      if (isNaN(prev) || isNaN(current)) {
        return; // insufficient data
      }

      let computation;
      switch (this.operation) {
        case '+':
          computation = prev + current;
          break;
        case '-':
          computation = prev - current;
          break;
        case '*':
          computation = prev * current;
          break;
        case '/':
          if (current === 0) {
            this.currentOperand = 'Error';
            this.previousOperand = '';
            this.operation = null;
            return;
          }
          computation = prev / current;
          break;
        case '%':
          computation = prev % current;
          break;
        default:
          return;
      }

      // Trim unnecessary trailing zeros.
      this.currentOperand = Number.isInteger(computation) ? computation.toString() : computation.toString();
      this.previousOperand = '';
      this.operation = null;
    }

    /** Clear the current entry */
    clear() {
      this.currentOperand = '';
    }

    /** Reset the entire calculator */
    allClear() {
      this.currentOperand = '';
      this.previousOperand = '';
      this.operation = null;
    }

    /** Initialize button click listeners */
    _initButtonListeners() {
      const buttons = document.querySelectorAll('.buttons button');
      buttons.forEach(button => {
        button.addEventListener('click', () => {
          const action = button.dataset.action;
          const value = button.dataset.value;

          switch (action) {
            case 'digit':
              this.appendNumber(value);
              break;
            case 'decimal':
              this.appendNumber('.');
              break;
            case 'operator':
              // Special handling for plus‑minus (±) and percentage (%).
              if (value === '±') {
                // Toggle sign of the current operand.
                if (this.currentOperand.startsWith('-')) {
                  this.currentOperand = this.currentOperand.slice(1);
                } else if (this.currentOperand !== '') {
                  this.currentOperand = '-' + this.currentOperand;
                }
              } else {
                this.chooseOperation(value);
              }
              break;
            case 'equals':
              this.compute();
              break;
            case 'clear':
              this.clear();
              break;
            case 'all-clear':
              this.allClear();
              break;
            default:
              break;
          }
          this.updateDisplay();
        });
      });
    }

    /** Initialize keyboard support */
    _initKeyboardListener() {
      document.addEventListener('keydown', e => {
        const key = e.key;
        // Allow only relevant keys.
        if (/[0-9]/.test(key)) {
          this.appendNumber(key);
        } else if (key === '.' || key === ',') {
          this.appendNumber('.');
        } else if (key === '+' || key === '-' || key === '*' || key === '/' || key === '%') {
          this.chooseOperation(key);
        } else if (key === 'Enter' || key === '=') {
          this.compute();
        } else if (key === 'Backspace') {
          this.clear();
        } else if (key === 'Escape') {
          this.allClear();
        } else if (key === 'c' || key === 'C') {
          this.clear();
        } else {
          return; // ignore other keys
        }
        this.updateDisplay();
        e.preventDefault();
      });
    }
  }

  // Expose Calculator globally for potential external use (e.g., tests).
  window.Calculator = Calculator;

  // Instantiate the calculator once the DOM is ready.
  document.addEventListener('DOMContentLoaded', () => {
    const displayEl = document.getElementById('display');
    if (!displayEl) {
      console.error('Calculator display element not found');
      return;
    }
    new Calculator(displayEl);
  });
})();
