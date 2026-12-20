ball_x = 561
paddle_x = 842.5
if ball_x < paddle_x:
    print("Move paddle left")
elif ball_x == paddle_x:
    print("Paddle is at the right position")
else:
    print("Move paddle right")