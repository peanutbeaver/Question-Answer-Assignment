# Question-Answer Game

A multiplayer number guessing game over TCP, written in Python.

The server picks a secret number between 1 and 100. Clients connect and ask yes/no questions like *"Is the number bigger than 50?"* until they find it. The first client to guess correctly wins, and the game ends for everyone else.

| Component | File | Role |
|---|---|---|
| **Server** | `server.py` | Holds the secret number and answers questions from many clients at once using `select` |
| **Client** | `client.py` | Finds the number with binary search, then makes its guess |

---

## How it works

```mermaid
flowchart LR
    Client1[Client] -- question --> Server
    Client2[Client] -- question --> Server
    Server -- answer --> Client1
    Server -- answer --> Client2
```

1. The **server** picks a random number from 1 to 100 and waits for clients.
2. Each **client** asks "bigger than X?" questions, halving the range each time (binary search).
3. When only one number is left, the client guesses it with `=`.
4. A correct guess wins (`Y`) and ends the game. A wrong guess loses (`K`).
5. After the game ends, the server answers every further message with `End` (`V`), and the remaining clients exit.

---

## Features

- TCP communication with Python sockets
- One server handles **several clients at once** with `select`
- Fixed-size binary messages built with `struct`
- Client finds the number in at most 7 questions using binary search

---

## Requirements

- Python 3
- No external libraries (standard library only)

---

## Usage

Start the server first, then one or more clients in other terminals.

### Server

```bash
python3 server.py <hostname> <port>
```

### Client

```bash
python3 client.py <hostname> <port>
```

### Example

```bash
# Terminal 1
python3 server.py localhost 10000

# Terminal 2, 3, ...
python3 client.py localhost 10000
```

The server prints the secret number when it starts. Each client prints its result: `Win`, `Lose` or `End`.

---

## Message format

Every message is packed with `struct` using the format `ci`: one character and one integer. Native byte order is used (no `!`).

### Client → Server

| Char | Meaning | Example |
|---|---|---|
| `<` | Is the number smaller than X? | `('<', 10)` |
| `>` | Is the number bigger than X? | `('>', 10)` |
| `=` | Is the number exactly X? (final guess) | `('=', 42)` |

### Server → Client

The integer is always `0` and is ignored.

| Char | Meaning | Client action |
|---|---|---|
| `I` | Yes | Keep asking |
| `N` | No | Keep asking |
| `Y` | Win, correct guess | Disconnect |
| `K` | Lose, wrong guess | Disconnect |
| `V` | End, someone else already won | Disconnect |

---

## Project structure

```
.
├── server.py   # Game server (select-based)
├── client.py   # Guessing client
└── README.md
```

---

## About

Built as a course assignment for **Telecommunication Networks** at Eötvös Loránd University (ELTE), Budapest.
