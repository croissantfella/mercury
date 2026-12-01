import pygame
import math
import time
import random
import tkinter
import sys
import os
from pynput import keyboard
from pathlib import Path

start = time.perf_counter()
pupiloffsetx, pupiloffsety = 0, 0

# ---------------path helper---------------

def resourcepath(relativepath):
    try:
        basepath = sys._MEIPASS
    except Exception:
        basepath = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(basepath, relativepath)

# ---------------atom model---------------

model = tkinter.Tk()
model.title("hey look its Hg-202")
model.geometry(f"750x500+{int(model.winfo_screenwidth() / 2 - 375)}+{int(model.winfo_screenheight() / 2 - 250)}")
model.config(bg="black")
model.resizable(False, False)

frame = tkinter.Frame(model, width=750, height=500, bg="black")
frame.pack()

model.update()

os.environ['SDL_WINDOWID'] = str(frame.winfo_id())

screen = pygame.display.set_mode((750, 500))
running = True

particles = []

for i in range(80):
    particles.append("proton")

for i in range(122):
    particles.append("neutron")

particlepos = []

for i in range(202):
    particlepos.append((math.cos(random.uniform(0, 2 * math.pi)) * random.uniform(0, 17) + 375, math.sin(random.uniform(0, 2 * math.pi)) * random.uniform(0, 17) + 250))

random.shuffle(particles)

def loop():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))

    for i in range(len(particles)):
        if particles[i] == "proton":
            pygame.draw.circle(screen, (255, 50, 100), (particlepos[i][0] + (math.cos(time.perf_counter() - start) * -5), particlepos[i][1] + (math.sin(time.perf_counter() - start) * 10)), 7.5)
        elif particles[i] == "neutron":
            pygame.draw.circle(screen, (75, 100, 255), (particlepos[i][0] + (math.cos(time.perf_counter() - start) * -5), particlepos[i][1] + (math.sin(time.perf_counter() - start) * 10)), 7.5)
    
    for i in range(2):
        electron = pygame.Rect(50, 50, 10, 10)
        
        electron.x = ((math.cos(((time.perf_counter() - start) * 0.5) + ((2 * math.pi) / 2) * (i - 1)) * 75) + 375)
        electron.y = ((math.sin(((time.perf_counter() - start) * 0.5) + ((2 * math.pi) / 2) * (i - 1)) * 37.5) + 250)
    
        pygame.draw.circle(screen, (125, 175, 255), (electron.x, electron.y), 2.5)

    for i in range(8):
        electron = pygame.Rect(50, 50, 10, 10)
        
        electron.x = ((math.cos(((time.perf_counter() - start) * 0.75) + ((2 * math.pi) / 8) * (i - 1)) * 125) + 375)
        electron.y = ((math.sin(((time.perf_counter() - start) * 0.75) + ((2 * math.pi) / 8) * (i - 1)) * 62.5) + 250)
    
        pygame.draw.circle(screen, (125, 175, 255), (electron.x, electron.y), 2.5)

    for i in range(18):
        electron = pygame.Rect(50, 50, 10, 10)
        
        electron.x = ((math.cos(((time.perf_counter() - start) * 1) + ((2 * math.pi) / 18) * (i - 1)) * 175) + 375)
        electron.y = ((math.sin(((time.perf_counter() - start) * 1) + ((2 * math.pi) / 18) * (i - 1)) * 87.5) + 250)
    
        pygame.draw.circle(screen, (125, 175, 255), (electron.x, electron.y), 2.5)

    for i in range(32):
        electron = pygame.Rect(50, 50, 10, 10)
        
        electron.x = ((math.cos(((time.perf_counter() - start) * 1.25) + ((2 * math.pi) / 32) * (i - 1)) * 225) + 375)
        electron.y = ((math.sin(((time.perf_counter() - start) * 1.25) + ((2 * math.pi) / 32) * (i - 1)) * 112.5) + 250)
    
        pygame.draw.circle(screen, (125, 175, 255), (electron.x, electron.y), 2.5)

    for i in range(18):
        electron = pygame.Rect(50, 50, 10, 10)
        
        electron.x = ((math.cos(((time.perf_counter() - start) * 1.5) + ((2 * math.pi) / 18) * (i - 1)) * 275) + 375)
        electron.y = ((math.sin(((time.perf_counter() - start) * 1.5) + ((2 * math.pi) / 18) * (i - 1)) * 137.5) + 250)
    
        pygame.draw.circle(screen, (125, 175, 255), (electron.x, electron.y), 2.5)

    for i in range(2):
        electron = pygame.Rect(50, 50, 10, 10)
        
        electron.x = ((math.cos(((time.perf_counter() - start) * 1.75) + ((2 * math.pi) / 2) * (i - 1)) * 325) + 375)
        electron.y = ((math.sin(((time.perf_counter() - start) * 1.75) + ((2 * math.pi) / 2) * (i - 1)) * 162.5) + 250)
    
        pygame.draw.circle(screen, (125, 175, 255), (electron.x, electron.y), 2.5)

    pygame.draw.circle(screen, (255, 255, 255), (375 + (math.cos(time.perf_counter() - start) * -5), 250 + (math.sin(time.perf_counter() - start) * 10)), 11)

    global pupiloffsetx, pupiloffsety

    if random.randint(1, 200) == 1:
        pupiloffsetx, pupiloffsety = random.randint(-3, 3), random.randint(-3, 3)

    pygame.draw.circle(screen, (0, 0, 0), (pupiloffsetx + 375 + (math.cos(time.perf_counter() - start) * -5), pupiloffsety + 250 + (math.sin(time.perf_counter() - start) * 10)), 7)

    pygame.display.flip()

    model.after(10, loop)

# ---------------element tile---------------

element = tkinter.Toplevel(model)
element.title("yummiest element 2016")
element.geometry(f"250x250+{int(element.winfo_screenwidth() / 2 - 750)}+{int(element.winfo_screenheight() / 2 - 125)}")
element.config(bg="black")
element.resizable(False, False)

Hg = tkinter.Label(element, text=f"Hg")
Hg.place(relx=0.5, rely=0.5, anchor="center")
Hg.config(fg="white", bg="black", font=("Consolas", 75))

Mercury = tkinter.Label(element, text=f"Mercury")
Mercury.place(relx=0.5, rely=0.85, anchor="center")
Mercury.config(fg="white", bg="black", font=("Consolas", 20))

AtomicNumber = tkinter.Label(element, text=f"80")
AtomicNumber.place(relx=0.025, rely=0.025, anchor="nw")
AtomicNumber.config(fg="white", bg="black", font=("Consolas", 25))

MassNumber = tkinter.Label(element, text=f"200.59")
MassNumber.place(relx=0.975, rely=0.025, anchor="ne")
MassNumber.config(fg="white", bg="black", font=("Consolas", 25))

# ---------------presentation---------------

guh = None
caption = None

def showimage(imagetoshow, txt, window):
    global guh, caption

    hideimage()

    img = tkinter.PhotoImage(file=Path(__file__).parent / "Assets" / imagetoshow).subsample(3, 3)

    caption = tkinter.Label(window, text=f"{txt}")
    caption.config(fg="white", bg="black", font=("Consolas", 12), wraplength=175)
    caption.place(relx=0, rely=0, anchor="n")

    guh = tkinter.Label(window, image=img)
    guh.image = img
    guh.place(relx=0.5, rely=((((thething.winfo_y() + thething.winfo_height()) / window.winfo_height()) + 1) / 2) - ((caption.winfo_height() / window.winfo_height()) / 2), anchor="center")

    caption.place_forget()

    time.sleep(0)

    caption.place(relx=0.5, rely=(guh.winfo_y() / window.winfo_height()) + 0.36, anchor="n")

def hideimage():
    global guh, caption

    if guh is not None:
        guh.place_forget()
        guh = None
        
    if caption is not None:
        caption.place_forget()
        caption = None

text = [""]

presentation = tkinter.Toplevel(model)
presentation.title("info")
presentation.geometry(f"375x500+{int(presentation.winfo_screenwidth() / 2 + 500)}+{int(presentation.winfo_screenheight() / 2 - 250)}")
presentation.config(bg="black")
presentation.resizable(False, False)

properties = tkinter.Label(presentation, text=f"Properties")
properties.place(relx=0, rely=0, anchor="nw")
properties.config(fg="white", bg="black", font=("Consolas", 15))

history = tkinter.Label(presentation, text=f"History")
history.place(relx=0, rely=0.05, anchor="nw")
history.config(fg="white", bg="black", font=("Consolas", 15))

modernutility = tkinter.Label(presentation, text=f"Modern_Utility")
modernutility.place(relx=0, rely=0.1, anchor="nw")
modernutility.config(fg="white", bg="black", font=("Consolas", 15))

miscellaneous = tkinter.Label(presentation, text=f"Miscellaneous")
miscellaneous.place(relx=0, rely=0.15, anchor="nw")
miscellaneous.config(fg="white", bg="black", font=("Consolas", 15))

thescary = tkinter.Label(presentation, text=f"The_Scary")
thescary.place(relx=0, rely=0.2, anchor="nw")
thescary.config(fg="white", bg="black", font=("Consolas", 15))

pointer = tkinter.Label(presentation, text=f"<")
pointer.place(relx=0.5, rely=0, anchor="ne")
pointer.config(fg="white", bg="black", font=("Consolas", 15))

thething = tkinter.Label(presentation)
forward = tkinter.Label(presentation)

articles = [properties, history, modernutility, miscellaneous, thescary]
article = articles[0]

inarticle = False

def maneuver(key):

    global article, inarticle, isdisplayed, text
    index = articles.index(article)

    if key == keyboard.Key.up:
        if index > 0:
            article = articles[index - 1]
    if key == keyboard.Key.down:
        if index < len(articles) - 1:
            article = articles[index + 1]

    pointer.place(relx=0.5, rely=article.winfo_y() / presentation.winfo_height(), anchor="ne")

    if key == keyboard.Key.enter and not inarticle:
        inarticle = True

        for i in articles:
            i.config(fg="black")

        pointer.config(fg="black")
        
        thething.place(relx=0, rely=0, anchor="nw")
        thething.config(fg="white", bg="black", font=("Consolas", 15), wraplength=presentation.winfo_width(), justify="left")

        forward.place(relx=0.98, rely=1, anchor="se")
        forward.config(fg="white", bg="black", font=("Consolas", 25), text=">")

        if article == properties:
            text = [
                "Properties_1 — Mercury, also known as quicksilver, is atomic number 80 on the periodic table. It is a transition metal in the 12th group and the 6th period. It has 80 electrons, 2 valence electrons, and 6 electron shells. Mercury is considered a heavy metal, having an atomic mass of 200.59 amu. Mercury has a melting point of -38.83°C (-37.89°F) and a boiling point of 356.73°C (674.11°F). Exposure to the element is toxic to humans.", 
                "Properties_2 — Mercury is the only metal that is a liquid at standard temperature and pressure. The element is reflectant with silvery coloration.", 
                "Properties_3 — Mercury in nature is most commonly found in cinnabar (mercuric sulfide). Hg-202, the isotope displayed in the model, is mercury's most common isotope."
            ]

        if article == history:
            text = [
                "History_And_Usage_1 — Cinnabar, the most common source of mercury, has been used by humans since the Neolithic Age. Over the course of history, mercury has been used in technology, medicine, alchemy, and several other fields.", 
                "History_And_Usage_2 — In ancient China, mercury was used for medicinal purposes and was not only thought to have general health benefits, but also to prolong life.",
                "History_And_Usage_3 — One of the most well known examples of mercury's medicinal use was when the first emperor of China, Qin Shi Huang Di, was administered a mixture of mercury and powdered jade intended as an elixir of immortality.",
                "History_And_Usage_4 — Surprisingly, toxic metal with rocks in it is not actually a delicious potion and the emperor was killed by ingesting the mixture. It turns out you're not supposed to drink mercury. At least, that's what doctors say. And what do they know? Things? Yes?",
                "History_And_Usage_5 — Chrysopoeia is the alchemical transmutation of yucky metals like iron into cool metals like gold. Such a transformation was the goal of many alchemists.",
                "History_And_Usage_6 — Alchemists commonly believed that mercury was the material from which all other metals originated and that, by altering the amount and quality of sulfur that a sample of it contained, any metal could be produced.",
                "History_And_Usage_7 — Although they were unsuccessful in creating gold, alchemists were able to create vermilion, a pigment which is basically powdered cinnabar. Vermilion held high value, but it was also toxic. For this reason, it is rarely used in modern times.",
                "History_And_Usage_9 — Mercury became an extremely important aspect of Spain's economy with the invention of the patio process, a method of extracting silver from ore which utilized mercury.",
                "History_And_Usage_10 — Significant mercury deposits were eventually discovered in Huancavelica, Peru. Over the course of three centuries, 100,000 tons of mercury were mined in Huancavelica alone.",
                "History_And_Usage_11 — Extensive mining without protective equipment resulted in countless miners experiencing mercury poisoning. As a result, many miners were left disabled. About 200 years after the discovery of the mercury deposits, the primary mine in Huancavelica suddenly collapsed, causing over 100 deaths. This event, in combination with several other factors, led to Spain's eventual abolishment of the mercury monopoly.",
                "History_And_Usage_12 — As mercury's toxicity became more evident throughout history and as a result of other determinants, the element's usage became less common and methods of its acquisition became more regulated.",
                "History_And_Usage_13 — Mercury has been applied in circuitry with mercury switches and relays, in measuring devices (specifically thermometers), and other common applications. Such applications have become mostly obsolete as mercury's usage in consumer products is largely restricted and more modern methods replace the ones for which mercury was required.",
                "History_And_Usage_14 — Mercury's modern utilization is limited mostly to industrial and laboratory settings, where it is used in specialized processes. Another common usage is for this guy from 2015 to put his hand in it. Good going, bud."
            ]

        if article == modernutility:
            text = ["Modern_Utility_1 — "]

        if article == miscellaneous:
            text = [
                "Miscellaneous_1 — The symbol for mercury on the periodic table is Hg. This comes from mercury's Latin name, hydrargyrum, which translates to \"water-silver.\" Real creative, guys.", 
                "Miscellaneous_2 — Hat makers in the 18th century often used mercuric nitrate to separate animal furs from the pelt. Due to the toxicity of mercuric nitrate, many hat makers experienced mercury poisoning. This led to the creation of the phrase \"mad as a hatter.\" I don't need to put a joke here because that's just kinda funny.", 
                "Miscellaneous_3 — Mercury is about 14 times denser than water, so even heavy elements like lead can float on its surface. I know this thanks to NileRed."
            ]

        if article == thescary:
            text = ["The_Scary_1 — go to.... bed...."]
            showimage(resourcepath("Assets/jeffthekillar.png"), "jeff the kill jeff the kill guy", presentation)

        thething.config(text=f"{text[0]}")

    if key == keyboard.Key.right:
        if text[0] != "" and len(text) > 1:
            hideimage()
            text.pop(0)
            thething.config(text=f"{text[0]}")

            if "Properties_2" in text[0]:
                showimage(resourcepath("Assets/thegoodstuff.png"), "Liquid mercury", presentation)
            if "Properties_3" in text[0]:
                showimage(resourcepath("Assets/cinnabon.png"), "Cinnabar", presentation)
            if "History_And_Usage_3" in text[0]:
                showimage(resourcepath("Assets/qinshihuangdi.png"), "Mercury #1 Fan 210 BC", presentation)
            if "History_And_Usage_4" in text[0]:
                showimage(resourcepath("Assets/doctorhealth.png"), "Supposed \"Smart Guy\"", presentation)
            if "History_And_Usage_6" in text[0]:
                showimage(resourcepath("Assets/symbol.png"), "The alchemical symbol for mercury", presentation)
            if "History_And_Usage_7" in text[0]:
                showimage(resourcepath("Assets/lacquerbox.png"), "A lacquer box colored with vermilion", presentation)
            if "History_And_Usage_9" in text[0]:
                showimage(resourcepath("Assets/patioprocess.png"), "Illustration of the patio process", presentation)
            if "History_And_Usage_10" in text[0]:
                showimage(resourcepath("Assets/mine.png"), "A mine in Huancavelica", presentation)
            if "History_And_Usage_14" in text[0]:
                showimage(resourcepath("Assets/tryathome.png"), "Try this at home, kids!", presentation)
            if "Miscellaneous_3" in text[0]:
                showimage(resourcepath("Assets/nigel.png"), "Thank you Nigel Red", presentation)
        else:
            inarticle = False
            hideimage()
            thething.place_forget()
            forward.place_forget()
            for i in articles:
                i.config(fg="white")
                pointer.config(fg="white")
            text = [""]

# ---------------start stuff---------------

keyboard.Listener(on_press=maneuver).start()
loop()
model.mainloop()
