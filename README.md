# Question-Answer-Assignment
Telecommunation Networks Course Assignment | Question, Answer. 

# A guessed the number, the server sends the message "End" (V) to every new client message, after which the clients exit.

Upon receiving Win (Y), Lose (K) and End (V) messages, the client disconnects and terminates the connection. In case of Yes (I) / No (N), it continue the questioning.
Use TCP for communication!
The server uses SELECT funtion to serve multiple clients!!!!!
If the game is over, the server send End (V) for every question!

Message format:
Form Client: bytes format one char (c), one integer (i). (struct) Do not use the byte order manipulation operator! ('!')
The char is: <: lower then, >: bigger then, =: equals
ex: ('>',10) //the number is bigger then 10
From Server: same bytes format , but the number is irrelevant (struct)
The char is: I: Yes, N: No, K: Quit, Y: Win, V: End
ex: ('V',0)

# Parameters of the script:

python3 client.py < hostname > < port number >
ex: python3 client.py localhost 10000
python3 server.py < hostname > < port number >
ex: python3 server.py localhost 10000
