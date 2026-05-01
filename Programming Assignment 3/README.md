# Assignment 3: Connect-4 Game AI Agent

## Overview
In this assignment, you will implement an AI agent that plays Connect-4 using adversarial search techniques. This assignment reinforces concepts from Week 5 of the course, including minimax search, alpha-beta pruning, and evaluation functions for game playing.

## Learning Objectives
- Implement the minimax algorithm with alpha-beta pruning
- Design effective evaluation functions for game states
- Understand the trade-offs between search depth and decision quality
- Apply game theory concepts to create a competitive AI player
- Optimize search efficiency through move ordering and pruning

## Game Rules
Connect-4 is a two-player game where:
- Players take turns dropping colored discs into a 7-column, 6-row grid
- Discs fall to the lowest available position in the selected column
- The goal is to connect four discs of your color horizontally, vertically, or diagonally
- The game ends when a player connects four or the board is full (draw)

## Assignment Details

### Implementation Components (80 points)

1. **Basic Functionality** - 25 points
   - AI initialization and valid move generation
   - Proper board state handling
   - Time limit compliance
   - All required methods implemented

2. **Strategic Play** - 20 points
   - Finding immediate winning moves
   - Blocking opponent wins
   - Strategic move selection
   - Proper win detection in all directions

3. **Minimax Algorithm** - 25 points
   - Correct minimax implementation with recursion
   - Alpha-beta pruning for efficiency
   - Consistent decision making
   - Efficient node exploration

4. **Evaluation Function** - 10 points
   - Strategic position evaluation
   - Center column preference
   - Pattern recognition
   - Effective board assessment

### Tournament Performance (20 points)

Your AI will compete against baseline agents:
- Random Player: Makes random legal moves
- Greedy Player: Takes immediate wins, blocks immediate losses
- Minimax-3: Basic minimax player with depth 3

## Implementation Requirements

### Required Methods

**Core Required Methods (must implement):**
- `get_move` - Returns the AI's chosen column
- `minimax` - Minimax algorithm with alpha-beta pruning
- `evaluate_board` - Evaluate board position strategically  
- `get_valid_moves` - Get list of valid columns
- `make_move` - Apply a move to the board
- `check_winner` - Detect four-in-a-row
- `is_terminal_state` - Check if game is over
- `order_moves` - Order moves for better pruning

**Helper Methods (provided in starter code):**
- `count_windows` - Count potential winning patterns
- `check_window_winner` - Check if a 4-cell window has a winner

### Method Signatures

```python
class Connect4AI:
    def __init__(self, player_id=1, search_depth=5):
        """
        Initialize the AI agent.
        
        Args:
            player_id: 1 or 2, indicating which player this AI represents
            search_depth: Maximum depth for minimax search
        """
        pass
    
    def get_move(self, board, time_limit=None):
        """
        Get the AI's move for the current board state.
        
        Args:
            board: 6x7 numpy array (0=empty, 1=player1, 2=player2)
            time_limit: Optional time limit in seconds
            
        Returns:
            Column index (0-6) for the chosen move
        """
        pass
    
    def minimax(self, board, depth, maximizing_player, alpha=-inf, beta=inf):
        """
        Minimax algorithm with alpha-beta pruning.
        
        Args:
            board: Current board state
            depth: Remaining search depth
            maximizing_player: True if maximizing, False if minimizing
            alpha: Alpha value for pruning
            beta: Beta value for pruning
            
        Returns:
            (score, best_column) tuple
        """
        pass
    
    def evaluate_board(self, board):
        """
        Evaluate the current board position.
        
        Args:
            board: Current board state
            
        Returns:
            Numeric score (positive favors AI, negative favors opponent)
        """
        pass
    
    def get_valid_moves(self, board):
        """Get list of valid column indices."""
        pass
    
    def make_move(self, board, col, player):
        """Apply a move to the board (return new board)."""
        pass
    
    def check_winner(self, board):
        """Check if there's a winner (return player_id or 0)."""
        pass
```

## Evaluation Function Guidelines

Your evaluation function should consider:

1. **Win/Loss States**: 
   - Return very high/low scores for terminal states
   - Prioritize earlier wins (use depth in calculation)

2. **Threats and Opportunities**:
   - Count potential four-in-a-rows
   - Three-in-a-row with open space = high value
   - Two-in-a-row with open spaces = moderate value

3. **Positional Advantages**:
   - Center column control (more connection possibilities)
   - Avoid filling columns that help opponent

4. **Defensive Considerations**:
   - Block opponent's three-in-a-rows
   - Prevent opponent from controlling center

## Example Usage

```python
# Initialize AI agent
ai = Connect4AI(player_id=1, search_depth=5)

# Example board state (0=empty, 1=AI, 2=opponent)
board = np.array([
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0],
    [0, 0, 2, 1, 0, 0, 0],
    [0, 2, 1, 2, 1, 0, 0]
])

# Get AI's move
chosen_column = ai.get_move(board, time_limit=5.0)
print(f"AI chooses column {chosen_column}")
```

## Testing and Debugging

1. **Unit Tests**:
   - Test win detection for all directions
   - Verify valid move generation
   - Check evaluation function on known positions

2. **Search Verification**:
   - Log nodes explored with and without pruning
   - Verify AI finds obvious wins in 1-2 moves
   - Check that pruning doesn't affect move quality

3. **Performance Testing**:
   - Measure time per move at different depths
   - Count nodes explored vs theoretical maximum
   - Test against baseline agents

## Common Pitfalls

1. **Board Representation**: Ensure consistent indexing (row 0 = top)
2. **Move Validation**: Check column isn't full before playing
3. **Pruning Errors**: Incorrect alpha-beta updates can prune optimal moves
4. **Evaluation Bugs**: Test symmetrical positions have equal scores
5. **Time Management**: Don't exceed time limits in tournament play

## Grading Rubric

| Component | Points | Description |
|-----------|---------|-------------|
| Basic Functionality | 25 | Valid moves, time limits, proper initialization |
| Strategic Play | 20 | Win detection, blocking, optimal moves |
| Minimax Implementation | 25 | Correct algorithm with alpha-beta pruning |
| Evaluation Function | 10 | Board assessment and position scoring |
| Tournament Performance | 20 | Win rates against baseline agents |
| **Total** | **100** | |

## Tournament Details

Your AI will play 10 games against each baseline agent (5 as player 1, 5 as player 2):

- **vs Random Player** (5 points): Must win ≥95% of games
- **vs Greedy Player** (5 points): Must win ≥80% of games  
- **vs Minimax-3** (10 points): Must win ≥60% of games

**Total Tournament Points: 20**

Time limit per move: 5 seconds

## Testing Your AI

### Comprehensive Testing with test_solution.py
**RECOMMENDED**: Use the provided testing script to get detailed feedback:
```bash
python test_solution.py your_solution.py
```

This script will:
- ✅ Check if all required methods are implemented
- ✅ Test basic game logic (moves, wins, time limits)
- ✅ Evaluate strategic play (winning moves, blocking, center preference)
- ✅ Analyze algorithm performance (minimax consistency, alpha-beta efficiency)
- ✅ Run tournament games against Random and Greedy players
- ✅ Provide estimated score and specific recommendations

Example output:
```
Testing Strategic Play:
  ✅ Takes immediate winning move
  ✅ Blocks opponent's winning move
  
Testing Tournament Performance:
  ✅ vs Random: 5/5 wins (100%)
  ✅ vs Greedy: 2/3 wins (67%)
  
Estimated Score: 85/100
👍 GOOD! Minor improvements could boost your score.
```

### Using the Game Engine
Test your AI against different opponents:
```python
from game_engine import Connect4Game

# Create game and AI
game = Connect4Game()
ai = Connect4AI(player_id=1, search_depth=5)

# Play against random opponent
from game_engine import RandomPlayer
opponent = RandomPlayer(player_id=2)

# Run a game
winner = game.play_game(ai, opponent, verbose=True)
print(f"Winner: Player {winner}")
```

### Using the Tournament System
Run multiple games to test performance:
```python
from tournament import Tournament

# Create tournament
tournament = Tournament()

# Add your AI
ai = Connect4AI(player_id=1, search_depth=4)
tournament.add_player("My AI", ai)

# Run against baseline opponents
results = tournament.run_tournament(games_per_matchup=10)
tournament.print_results(results)
```

### Performance Benchmarks
Your AI should achieve these minimum win rates:
- vs Random Player: ≥95% wins
- vs Greedy Player: ≥80% wins
- vs Basic Minimax: ≥60% wins

### Time Performance
- Moves should complete within 5 seconds
- Deeper search (depth 6+) is better if time permits
- Use iterative deepening for time management

### Testing Checklist
✅ AI finds obvious wins in 1-2 moves
✅ AI blocks opponent's immediate wins
✅ AI prefers center columns
✅ Minimax returns consistent moves
✅ Alpha-beta pruning reduces nodes explored
✅ Time limit is respected

## Submission

### File Naming Convention
**IMPORTANT**: Your submission file must be named using your student ID followed by `_pa3.py`

Format: `700763328_pa3.py`

Example: `700763328_pa3.py`

### Submission Requirements
1. Submit a single Python file with the correct naming format
2. Your file must contain the `Connect4AI` class with all required methods
3. Include your name and student ID as comments at the top of the file:
   ```python
   """
   CS5700 - Assignment 3: Connect-4 AI Agent
   Student Name: Karuturi Sai Chandana
   Student ID: 700763328
   """
   ```
4. Your code must be compatible with Python 3.8+
5. You may use numpy for array operations
6. Do not include any test code in `if __name__ == "__main__":` blocks
7. Do not use external game-playing or AI libraries

### Brightspace Submission Instructions

1. **File Name**: Your Python file must be named `700763328_pa3.py` (replace with your actual 9-digit student ID)
2. **File Format**: Submit only the Python file (.py) - no zip files or additional materials  
3. **Student ID**: Include your 9-digit student ID as a comment at the top of your file
4. **Submit to**: CS5700 Assignment 3 submission area in Brightspace
5. **Deadline**: Check the course schedule in Brightspace for the exact due date
6. **Late Policy**: Follow the late submission policy outlined in the course syllabus

### Before Submission Checklist:
□ Run the provided test cases to verify your implementation  
□ Ensure your file follows the naming convention: `700763328_pa3.py`  
□ Test your AI against various difficulty levels  
□ Verify all required methods are implemented  
□ Include your name and student ID in the file header comments

## Self-Directed Learning Approach

This course follows a self-directed learning model. Use the provided materials, test your implementation thoroughly with the provided test cases, and refer to the game AI and minimax algorithm resources for guidance. Focus on understanding adversarial search and game theory principles.

## Academic Integrity

This is an individual assignment. You may discuss strategies with classmates, but all code must be your own. Do not use external game-playing libraries or copy evaluation functions from online sources.