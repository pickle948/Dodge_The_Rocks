import random
import time



print("🌑 Welcome to DODGE THE ROCKS!")
print("Avoid the falling rocks as long as you can!")
print("Use 'A' to move left, 'D' to move right, and 'Q' to quit.\n")

player_position = 3
score = 0
speed = 1.0
streak = 0
game_running = True
speed_modifier = 0

while game_running == True:

    rock_position = random.randint(1, 5)
    print(f"Rock is falling in lane {rock_position}")
    print(f'Player is in lane {player_position}')
    print(f'Score = {score}')

    move = input("Move (A/D/Q): ").strip().upper()

    if move ==  "Q":
        print("You quit the game!")
        break

    if move == "A" and player_position > 1: player_position -= 1
    elif move == "D" and player_position < 5: player_position += 1
    else: print('You stayed in the same lane.')
    print(player_position)

    if player_position != rock_position:
        print('You dodged the rock!')
        score += 1
        streak += 1
        speed_modifier += 1
        while speed_modifier == 5:
            print("⚡ The rocks are falling faster!")
            speed_modifier = 0
            speed = speed - 0.1
            if speed > 0.2:
                speed = speed + 0.1
        while streak == 3:
            print("🔥 DODGE STREAK!")
            score += 2
            streak = 0
    else:
        print('You have been hit by the rock!')
        break

    print(f"[1][2][3][4][5]")

    time.sleep(speed)

print(f"Game Over! Your final score was {score}")
print("Thanks for playing DODGE THE ROCKS!")