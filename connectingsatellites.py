import pgzrun,random,pyautogui
WIDTH,HEIGHT = pyautogui.size()
satellite = []
r = random.randint(5,8)
for i in range(r):
    s = Actor("sat.png")
    s.pos = random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
    satellite.append(s)
nextsatellite = 0   
lines = []    
def draw():
    screen.blit("space.png",(0,0))
    for i,s in enumerate(satellite):
        s.draw()
        screen.draw.text(str(i+1),(s.pos[0]-30,s.pos[1]-30))
    for i in lines:
        screen.draw.line(i[0],i[1],"white")
             
def on_mouse_down(pos):
    global nextsatellite,lines
    if nextsatellite < r :
        if satellite[nextsatellite].collidepoint(pos):
            if nextsatellite :
                lines.append((satellite[nextsatellite-1].pos,satellite[nextsatellite].pos))
                nextsatellite += 1
            else:
                nextsatellite += 1    
        else:
            lines = []
            nextsatellite = 0 


pgzrun.go()