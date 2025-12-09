import time
import pygame

pygame.mixer.init()
# Load the .m4a file
pygame.mixer.music.load("pomodoro_start_converted.mp3")

def twentyFive():
    totalTime = 25*60;
    pygame.mixer.music.play()
    print("Pomodoro")
    for remaining in range(totalTime, 0, -1):
        mins, secs = divmod(remaining, 60)
        print(f"{mins:02d}:{secs:02d}", end="\r")
        time.sleep(1)

def smallBreaks():
    totalTime = 5*60;
    print("Short break")
    for reminaing in range(totalTime,0,-1):
        mins, secs = divmod(reminaing,60)
        print(f"{mins:02d}:{secs:02d}", end="\r");
        time.sleep(1);

def longBreak():
    totalTime = 15*60;
    print("Long break")
    for reminaing in range(totalTime,0,-1):
        mins, secs = divmod(reminaing,60)
        print(f"{mins:02d}:{secs:02d}", end="\r");
        time.sleep(1)
        
print("Start Pomodoro");
countPomodoros = 0;
while 1==1:
    twentyFive();
    countPomodoros=countPomodoros+1;
    if countPomodoros == 5:
        longBreak();
        countPomodoros = 0;
    else:
        smallBreaks();