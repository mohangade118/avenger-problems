"""
Service for word finding operations in grids
"""
from typing import List, Dict, Tuple


class WordFinderService:
    """Service for word finding operations in grids"""

    # 8 directions: right, left, down, up, diagonal down-right, diagonal down-left, diagonal up-right, diagonal up-left
    DIRECTIONS = [
        (0, 1),    # right
        (0, -1),   # left
        (1, 0),    # down
        (-1, 0),   # up
        (1, 1),    # diagonal down-right
        (1, -1),   # diagonal down-left
        (-1, 1),   # diagonal up-right
        (-1, -1)   # diagonal up-left
    ]

    @classmethod
    def find_word_in_grid(cls, grid: List[List[str]], word: str) -> List[List[Tuple[int, int]]]:
        """
        Find a word in the grid in all 8 directions

        Args:
            grid: 2D array of letters
            word: Word to find

        Returns:
            List of position lists for each occurrence of the word
        """
        positions = []
        rows = len(grid)

        if rows == 0:
            return positions

        # Search from each position
        for row in range(rows):
            try:
                cols = len(grid[row])
            except (IndexError, TypeError):
                continue

            for col in range(cols):
                try:
                    if grid[row][col] == word[0]:  # First letter matches
                        # Try each direction
                        for dr, dc in cls.DIRECTIONS:
                            found_positions = [(row, col)]
                            match = True

                            for i in range(1, len(word)):
                                new_row = row + (dr * i)
                                new_col = col + (dc * i)

                                # Check bounds
                                if new_row < 0 or new_row >= rows:
                                    match = False
                                    break

                                # Check column bounds
                                try:
                                    if new_col < 0 or new_col >= len(grid[new_row]):
                                        match = False
                                        break
                                except (IndexError, TypeError):
                                    match = False
                                    break

                                # Check letter match
                                try:
                                    if grid[new_row][new_col] != word[i]:
                                        match = False
                                        break
                                except (IndexError, TypeError):
                                    match = False
                                    break

                                found_positions.append((new_row, new_col))

                            if match:
                                positions.append(found_positions)
                except (IndexError, TypeError):
                    continue

        return positions

    @classmethod
    def find_words_in_grid(cls, grid: List[List[str]], word_list: str) -> Dict:
        """
        Find all words in grid

        Args:
            grid: 2D array of letters
            word_list: Comma-separated list of words to find

        Returns:
            Dictionary with found words, positions, and statistics

        Raises:
            Exception: If word finding fails
        """
        try:
            # Parse word list
            words = [w.strip().upper() for w in word_list.split(',')]

            # Find all words and their positions
            all_positions = {}
            found_words = []

            for word in words:
                positions = cls.find_word_in_grid(grid, word)
                if positions:
                    all_positions[word] = positions[0] if positions else []
                    found_words.append(word)

            return {
                "found_words": found_words,
                "all_positions": all_positions,
                "total_found": len(found_words),
                "total_searched": len(words)
            }
        except Exception as e:
            raise Exception(f"Error finding words: {str(e)}")

