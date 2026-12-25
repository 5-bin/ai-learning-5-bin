def main():
    n = int(input())
    names = []

    for _ in range(n):
        name = input()
        names.append(name)

    m = int(input())
    for _ in range(m):
        u, v = map(int, input().split())
        names[u - 1] = "I_love_" + names[v - 1]

    print(names[0])


if __name__ == "__main__":
    main()
