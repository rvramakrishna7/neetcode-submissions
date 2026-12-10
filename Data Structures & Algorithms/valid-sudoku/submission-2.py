class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)
        n = len(board)
        for r in range(n):
            for c in range(n):
                value = board[r][c]
                if value == ".":
                    continue
                if value in rows[r] or value in cols[c] or value in boxes[(r // 3, c // 3)]:
                    return False
                rows[r].add(value)
                cols[c].add(value)
                boxes[(r // 3, c // 3)].add(value)
        return True