import socket
import struct
import sys

FMT = 'ci'
SIZE = struct.calcsize(FMT)


def recv_all(sock, n):
    data = b''
    while len(data) < n:
        chunk = sock.recv(n - len(data))
        if not chunk:
            return None
        data += chunk
    return data


def ask(sock, op, value):
    sock.sendall(struct.pack(FMT, op, value))
    data = recv_all(sock, SIZE)
    if data is None:
        return b'V'
    answer, _ = struct.unpack(FMT, data)
    return answer


def main():
    host = sys.argv[1]
    port = int(sys.argv[2])

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((host, port))

        low, high = 1, 100
        while True:
            if low < high:
                mid = (low + high) // 2
                answer = ask(sock, b'>', mid)
                if answer == b'I':
                    low = mid + 1
                elif answer == b'N':
                    high = mid
            else:
                answer = ask(sock, b'=', low)

            if answer in (b'Y', b'K', b'V'):
                print({b'Y': 'Win', b'K': 'Lose', b'V': 'End'}[answer])
                break


if __name__ == '__main__':
    main()