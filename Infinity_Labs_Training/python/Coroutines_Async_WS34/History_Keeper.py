def history_keeper(n):
    lst = []
    while True:
        tmp_val = yield lst
        lst.append(tmp_val)
        lst = lst[-1:-(n+1):-1]

def main():
    hk = history_keeper(3)
    print(next(hk))
    print(hk.send(1))
    print(hk.send(2))
    print(hk.send(3))
    print(hk.send(4))
    print(hk.send(5))

if __name__ == '__main__':
    main()