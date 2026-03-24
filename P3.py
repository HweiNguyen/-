def knight_moves(i, j, n, m):
    moves = [
        (2, 1), (2, -1), (-2, 1), (-2, -1),
        (1, 2), (1, -2), (-1, 2), (-1, -2)
    ]
    
    result = []
    
    for di, dj in moves:
        ni, nj = i + di, j + dj
        if 0 <= ni < n and 0 <= nj < m:
            result.append((ni, nj))
    
    return result


def min_knight_sum(A):
    n = len(A)
    m = len(A[0])
    
    min_sum = float('inf')
    best_pair = None
    
    for i in range(n):
        for j in range(m):
            for ni, nj in knight_moves(i, j, n, m):
                s = A[i][j] + A[ni][nj]
                if s < min_sum:
                    min_sum = s
                    best_pair = ((i, j), (ni, nj))
    
    return best_pair, min_sum


def main():
    n = int(input("Nhập số hàng (n): "))
    m = int(input("Nhập số cột (m): "))
    
    print("Nhập ma trận:")
    A = []
    for _ in range(n):
        row = list(map(int, input().split()))
        A.append(row)
    
    pair, s = min_knight_sum(A)
    
    print("2 vị trí:", pair)
    print("Tổng nhỏ nhất:", s)


if __name__ == "__main__":
    main()