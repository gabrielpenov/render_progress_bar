while True:                     #will keep everything working
    try:                         #will ask for the number of frames.
        frames = int(input("How many frames? "))
    except ValueError:          #if someone types letters it will trigger
        print("Digite um número!")
        continue                #and then repeat the loop

    if frames > 0:                  #if the value > 0 break the loop
        break

while True:
    try:
        frame_atual = int(input("Which frame is rendering now? "))
    except ValueError:
        print("Digite um número!")
        continue
    
    if frame_atual >= 0 and frame_atual <= frames:
        break


bar_width = 20

filled = int((frame_atual / frames) * bar_width)

empty = bar_width - filled

bar = ""

for _ in range(filled):
    bar = bar + "#"

for _ in range(empty):
    bar = bar + "-"

percent = (frame_atual / frames) * 100
print(f"[{bar}] {percent:.2f}%")