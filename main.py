import os, sys
sys.setrecursionlimit(10000)

GOAL = (1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,0)
MD = [[0]*16 for _ in range(16)]
for t in range(1,16):
    gr,gc = divmod(t-1,4)
    for p in range(16):
        r,c = divmod(p,4)
        MD[t][p] = abs(r-gr)+abs(c-gc)

def heuristic(board):
    h = 0
    for p,t in enumerate(board):
        if t: h += MD[t][p]
    # linear conflicts
    for r in range(4):
        tiles = [board[r*4+c] for c in range(4) if board[r*4+c] and (board[r*4+c]-1)//4 == r]
        for i in range(len(tiles)):
            for j in range(i+1,len(tiles)):
                if tiles[i] > tiles[j]: h += 2
    for c in range(4):
        tiles = [board[r*4+c] for r in range(4) if board[r*4+c] and (board[r*4+c]-1)%4 == c]
        for i in range(len(tiles)):
            for j in range(i+1,len(tiles)):
                if tiles[i] > tiles[j]: h += 2
    return h

def solvable(board):
    tiles=[t for t in board if t]
    inv=sum(1 for i in range(15) for j in range(i+1,15) if tiles[i]>tiles[j])
    row_from_bottom=4-(board.index(0)//4)
    return (inv+row_from_bottom)%2==1

def solve(board):
    if not solvable(board): return -1
    board = list(board)
    blank = board.index(0)
    bound = heuristic(board)
    path = [blank]
    while True:
        t = dfs(board, blank, 0, bound, -1)
        if t == -1:
            return bound
        bound = t

def dfs(board, blank, g, bound, prev):
    h = heuristic(board)
    f = g + h
    if f > bound: return f
    if h == 0: return -1
    min_next = 10**9
    r,c = divmod(blank,4)
    for nb in (blank-4 if r>0 else -1, blank+4 if r<3 else -1, blank-1 if c>0 else -1, blank+1 if c<3 else -1):
        if nb < 0 or nb == prev: continue
        board[blank],board[nb] = board[nb],board[blank]
        t = dfs(board, nb, g+1, bound, blank)
        board[blank],board[nb] = board[nb],board[blank]
        if t == -1: return -1
        if t < min_next: min_next = t
    return min_next

def main():
    data = None
    out_path = None
    if os.path.isdir('/input'):
        for fn in sorted(os.listdir('/input')):
            if fn.endswith('.in'):
                with open(os.path.join('/input', fn)) as f:
                    data = f.read()
                os.makedirs('/output', exist_ok=True)
                out_path = os.path.join('/output', fn[:-3] + '.out')
                break
    if data is None:
        data = sys.stdin.read()
    nums = list(map(int, data.split()))
    answers = []
    for i in range(0, len(nums) - 15, 16):
        answers.append(str(solve(tuple(nums[i:i+16]))))
    if not answers:
        answers = ['0']
    text = '\n'.join(answers) + '\n'
    if out_path:
        with open(out_path, 'w') as f:
            f.write(text)
    else:
        sys.stdout.write(text)

if __name__ == '__main__':
    main()
