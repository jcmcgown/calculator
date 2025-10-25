# Calculator Program

A graphical calculator application built with Python and tkinter that mimics the interface and functionality of a real calculator.

## Features

- **Realistic Interface**: Black display screen with white text, just like a real calculator
- **Standard Operations**: Addition (+), Subtraction (-), Multiplication (×), Division (÷)
- **Special Functions**: 
  - Clear (C) - Reset the calculator
  - Sign Toggle (±) - Change positive/negative
  - Percentage (%) - Convert to percentage
  - Decimal Point (.) - For decimal numbers
- **Error Handling**: Displays "Error" for invalid operations (like division by zero)
- **Continuous Calculations**: Chain multiple operations together

## How to Run

1. Make sure you have Python installed on your system
2. Run the calculator with:
   ```
   python calculator.py
   ```

## How to Use

1. **Numbers**: Click number buttons (0-9) to input numbers
2. **Operations**: Click +, -, ×, or ÷ to perform calculations
3. **Equals**: Click = to get the result
4. **Clear**: Click C to reset the calculator
5. **Decimal**: Click . to add decimal points
6. **Sign**: Click ± to toggle between positive and negative
7. **Percentage**: Click % to convert the current number to a percentage

## Button Layout

```
[ C ] [ ± ] [ % ] [ ÷ ]
[ 7 ] [ 8 ] [ 9 ] [ × ]
[ 4 ] [ 5 ] [ 6 ] [ - ]
[ 1 ] [ 2 ] [ 3 ] [ + ]
[   0   ] [ . ] [ = ]
```

## Color Scheme

- **Display**: Black background with white text
- **Numbers**: Dark gray (#4A4A4A)
- **Operators**: Orange (#FF9500)
- **Clear**: Red (#FF6B6B)

The calculator window is fixed at 300x400 pixels and cannot be resized to maintain the calculator-like appearance.
