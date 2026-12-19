ball_x = 300
paddle_x = 300
if ball_x < paddle_x:
    print("Move paddle left")
elif ball_x == paddle_x:
    print("Paddle is at the right position")
else:
    print("Move paddle right")