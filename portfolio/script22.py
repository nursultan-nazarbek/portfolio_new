import pygame
pygame.init()
pygame.mixer.init()
bot_stoit_img = pygame.image.load("bot_stoit.png")
bot_edet_p_img = pygame.image.load("bot_edet_p.png")
bot_stoit_p_img = pygame.image.load("bot_stoit_p.png")
bot_edet_img = pygame.image.load("bot_edet.png")
fon_img = pygame.image.load("fon.jpeg")
fon_2_img = pygame.image.load("fon_2.png")
fon_3_img = pygame.image.load("fon_3.jpeg")
red_da_img = pygame.image.load("red_da.png")
red_net_img = pygame.image.load("red_net.png")
blue_da_img = pygame.image.load("blue_da.png")
blue_net_img = pygame.image.load("blue_net.png")
green_da_img = pygame.image.load("green_da.png")
green_net_img = pygame.image.load("green_net.png")
orange_da_img = pygame.image.load("orange_da.png")
orange_net_img = pygame.image.load("orange_net.png")
white_da_img = pygame.image.load("white_da.png")
white_net_img = pygame.image.load("white_net.png")
black_da_img = pygame.image.load("black_da.png")
black_net_img = pygame.image.load("black_net.png")
feol_da_img = pygame.image.load("feol_da.png")
feol_net_img = pygame.image.load("feol_net.png")
yel_net_img = pygame.image.load("yel_net.png")
yel_da_img = pygame.image.load("yel_da.png")
okno_img = pygame.image.load("okno.png")
portal_img = pygame.image.load("portal.png")
foto_dino_img = pygame.image.load("foto_dino.jpeg")
foto_piezo_img = pygame.image.load("foto_piezo.jpeg")
bot_stoit_img = pygame.transform.scale(bot_stoit_img, (400, 240))
bot_edet_img = pygame.transform.scale(bot_edet_img, (400, 240))
bot_stoit_p_img = pygame.transform.scale(bot_stoit_p_img, (400, 240))
bot_edet_p_img = pygame.transform.scale(bot_edet_p_img, (400, 240))
fon_img = pygame.transform.scale(fon_img, (1200, 800))
fon_2_img = pygame.transform.scale(fon_2_img, (1200, 800))
fon_3_img = pygame.transform.scale(fon_3_img, (1200, 800))
red_da_img = pygame.transform.scale(red_da_img, (100, 100))
red_net_img = pygame.transform.scale(red_net_img, (100, 100))
blue_da_img = pygame.transform.scale(blue_da_img, (100, 100))
blue_net_img = pygame.transform.scale(blue_net_img, (100, 100))
green_da_img = pygame.transform.scale(green_da_img, (100, 100))
green_net_img = pygame.transform.scale(green_net_img, (100, 100))
orange_da_img = pygame.transform.scale(orange_da_img, (100, 100))
orange_net_img = pygame.transform.scale(orange_net_img, (100, 100))
white_net_img = pygame.transform.scale(white_net_img, (100, 100))
white_da_img = pygame.transform.scale(white_da_img, (100, 100))
black_net_img = pygame.transform.scale(black_net_img, (100, 100))
black_da_img = pygame.transform.scale(black_da_img, (100, 100))
feol_net_img = pygame.transform.scale(feol_net_img, (100, 100))
feol_da_img = pygame.transform.scale(feol_da_img, (100, 100))
yel_net_img = pygame.transform.scale(yel_net_img, (100, 100))
yel_da_img = pygame.transform.scale(yel_da_img, (100, 100))
okno_img = pygame.transform.scale(okno_img, (2000, 600))
okno2_img = pygame.transform.scale(okno_img, (1200, 600))
portal_img = pygame.transform.scale(portal_img, (150, 150))
foto_dino_img = pygame.transform.scale(foto_dino_img, (360,240))
foto_piezo_img = pygame.transform.scale(foto_piezo_img, (360,240))
jump_sound = pygame.mixer.Sound("jump.mp3")
portal_sound = pygame.mixer.Sound("portal.mp3")
clik_sound = pygame.mixer.Sound("clik.mp3")
edet_sound = pygame.mixer.Sound("edet.mp3")
red_redit_img = red_net_img
blue_redit_img = blue_net_img
green_redit_img = green_net_img
orange_redit_img = orange_net_img
white_redit_img = white_net_img
black_redit_img = black_net_img
feol_redit_img = feol_net_img
yel_redit_img = yel_net_img
width, height = 1200, 800
win = pygame.display.set_mode((width, height))
pygame.display.set_caption("Portfolio")
is_right = False
c = False
l = 'r'
a = 0
b = 0
g = 0
o = 0
w = 0
bl = 0
y = 0
f = 0
knopka = 0
ekran = 1
is_left = False
bot_x = 0
bot_y = 400
bot_vel_y = 0
gravity = 1
jump_height = -18
is_jumping = False
font = pygame.font.SysFont("Arial", 30)
clock = pygame.time.Clock()
run = True
while run:
    clock.tick(60)
    win.fill((255, 255, 255))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    if ekran == 1:
        win.blit(fon_img, (0,0))
    if ekran == 2:
        win.blit(fon_2_img, (0,0))
    if ekran == 3:
        win.blit(fon_3_img, (0, 0))
    keys = pygame.key.get_pressed()
    if a == 0 and b == 0 and g == 0 and o == 0:
        if keys[pygame.K_RIGHT]:
            bot_x += 10
            l = 'r'
            win.blit(bot_edet_img, (bot_x, bot_y))
        if keys[pygame.K_LEFT]:
            bot_x -= 10
            l = 'l'
            win.blit(bot_edet_p_img, (bot_x, bot_y))
        if not keys[pygame.K_RIGHT] and not keys[pygame.K_LEFT]:
            if l == 'r':
                win.blit(bot_stoit_img, (bot_x, bot_y))
            else:
                win.blit(bot_stoit_p_img,(bot_x,bot_y))
        if keys[pygame.K_SPACE] and not is_jumping:
            bot_vel_y = jump_height
            jump_sound.play()
            is_jumping = True
    if is_jumping:
        bot_y += bot_vel_y
        bot_vel_y += gravity
        if bot_y >= 400:
             bot_y = 400
             bot_vel_y = 0
             is_jumping = False

    if bot_x >= 200 and bot_x <= 300 and bot_y <=250 and ekran == 1:
        red_redit_img = red_da_img
        a = 1
        if a == 0:
            clik_sound.play()
            a = 1

    if a == 1:
        win.blit(okno_img, (-400, 200))
        win.blit(knopka_11_text, (150, 400))
        win.blit(knopka_12_text, (150, 450))
        win.blit(knopka_13_text, (150, 500))
        win.blit(knopka_14_text, (150, 550))
        win.blit(knopka_15_text, (150, 600))
    if a == 1 and keys[pygame.K_ESCAPE]:
        a = 0
    if a == 0:
        red_redit_img = red_net_img

    if bot_x >= 400 and bot_x <= 500 and bot_y <=250 and ekran == 1:
        blue_redit_img = blue_da_img
        b = 1
        if b == 0:
            clik_sound.play()
            b = 1


    if b == 1:
        win.blit(okno_img, (-400, 200))
        win.blit(knopka_21_text, (150, 400))
        win.blit(knopka_22_text, (150, 450))
        win.blit(knopka_23_text, (150, 500))
        win.blit(knopka_24_text, (150, 550))
    if b == 1 and keys[pygame.K_ESCAPE]:
        b = 0
    if b == 0:
        blue_redit_img = blue_net_img
    if bot_x >= 600 and bot_x <= 700 and bot_y <=250 and ekran == 1:
        green_redit_img = green_da_img
        g = 1
        if g == 0:
            clik_sound.play()
            g = 1

    if g == 1:
        win.blit(okno_img, (-400, 200))
        win.blit(knopka_31_text, (150, 400))
        win.blit(knopka_32_text, (150, 450))
        win.blit(knopka_33_text, (150, 500))
        win.blit(knopka_34_text, (150, 550))
    if g == 1 and keys[pygame.K_ESCAPE]:
        g = 0
    if g == 0:
        green_redit_img = green_net_img
    if bot_x >= 800 and bot_x <= 900 and bot_y <=250 and ekran == 1:
        orange_redit_img = orange_da_img
        o = 1
        if o == 0:
            clik_sound.play()
            o = 1

    if o == 1:
        win.blit(okno_img, (-400, 200))
        win.blit(knopka_41_text, (150, 400))
        win.blit(knopka_42_text, (150, 450))
        win.blit(knopka_43_text, (150, 500))
        win.blit(knopka_44_text, (150, 550))
    if o == 1 and keys[pygame.K_ESCAPE]:
        o = 0
    if o == 0:
        orange_redit_img = orange_net_img

    if bot_x >= 200 and bot_x <= 300 and bot_y <=250 and ekran == 2:
        white_redit_img = white_da_img
        w = 1
        if w == 0:
            clik_sound.play()
            w = 1


    if w == 1:
        win.blit(okno_img, (-400, 200))
        win.blit(knopka_51_text, (150, 400))
        win.blit(knopka_52_text, (150, 440))
        win.blit(knopka_53_text, (150, 480))
        win.blit(knopka_54_text, (150, 520))
        win.blit(knopka_55_text, (150, 560))
        win.blit(knopka_56_text, (150, 600))
    if w == 1 and keys[pygame.K_ESCAPE]:
        w = 0
    if w == 0:
        white_redit_img = white_net_img




    if bot_x >= 400 and bot_x <= 500 and bot_y <=250 and ekran == 2:
        black_redit_img = black_da_img
        bl = 1
        if bl == 0:
            clik_sound.play()
            bl = 1

    if bl == 1:
        ekran = 3
    if bl == 0:
        black_redit_img = black_net_img
    if bot_x >= 600 and bot_x <= 700 and bot_y <=250 and ekran == 2:
        feol_redit_img = feol_da_img
        f = 1
        if f == 0:
            clik_sound.play()

            f = 1

    if f == 1:
        win.blit(okno_img, (-400, 200))
        win.blit(knopka_71_text, (150, 400))
        win.blit(knopka_72_text, (150, 450))
        win.blit(knopka_73_text, (150, 500))
        win.blit(knopka_74_text, (150, 550))
    if f == 1 and keys[pygame.K_ESCAPE]:
        f = 0
    if f == 0:
        feol_redit_img = feol_net_img
    if bot_x >= 800 and bot_x <= 900 and bot_y <=250 and ekran == 2:
        yel_redit_img = yel_da_img
        y = 1
        if y == 0:
            clik_sound.play()
            y = 1


    if y == 1:
        win.blit(okno_img, (-400, 200))
        win.blit(knopka_8_text, (150, 400))
    if y == 1 and keys[pygame.K_ESCAPE]:
        y = 0
    if y == 0:
        yel_redit_img = yel_net_img





    if ekran == 1:
        win.blit(portal_img, (1100,450))
    if ekran == 2:
        win.blit(portal_img, (-50,450))
    if bot_x >= 900 and ekran == 1:
        ekran = 2
        bot_x = 0
        portal_sound.play()
    if bot_x <= -100 and ekran == 2:
        ekran = 1
        bot_x = 0
        l = 'r'
        portal_sound.play()
    if ekran == 3 and keys[pygame.K_ESCAPE]:
        bl = 0
        ekran = 2


    obuchenie_text = font.render(f"Обучение: {''}", True, (255, 255, 255))
    obuchenie1_text = font.render(f"Стрелка вправо - движение вправо: {''}", True, (255, 255, 255))
    obuchenie2_text = font.render(f"Стрелка влево - движение в лево {''}", True, (255, 255, 255))
    obuchenie3_text = font.render(f"Пробел - прыжок {''}", True, (255, 255, 255))
    obuchenie4_text = font.render(f"Нажмите на кнопку для просмотра информации {''}", True, (255, 255, 255))
    obuchenie5_text = font.render(f"Для выхода нажмите кнопку ESC {''}", True, (255, 255, 255))
    obuchenie6_text = font.render(f"Попробуйте зайти в портал {''}", True, (255, 255, 255))
    bot_x_text = font.render(f"x {bot_x}", True, (255, 255, 255))
    bot_y_text = font.render(f"y {bot_y}", True, (255, 255, 255))
    knopka_11_text = font.render(f"Меня зовут Нурсултан.{''}", True, (255, 255, 255))
    knopka_12_text = font.render(f" Мне 13 лет, я живу в Астане и закончил 8 класс.{''}", True, (255, 255, 255))
    knopka_13_text = font.render(f" Я увлекаюсь программированием, робототехникой и 3D-печатью.{''}", True, (255, 255, 255))
    knopka_14_text = font.render(f" Мне нравится создавать собственные проекты,{''}", True, (255, 255, 255))
    knopka_15_text = font.render(f" изучать новые технологии и искать интересные решения различных задач. {''}", True, (255, 255, 255))

    knopka_21_text = font.render(f"Моя цель — развивать навыки программирования,{''}", True, (255, 255, 255))
    knopka_22_text = font.render(f"создавать собственные игры, проекты и устройства.{''}", True, (255, 255, 255))
    knopka_23_text = font.render(f"Я хочу изучать новые технологии и применять свои знания на практике.{''}", True,(255, 255, 255))
    knopka_24_text = font.render(f"Мне интересно заниматься созданием технических проектов и робототехникой.{''}", True, (255, 255, 255))

    knopka_31_text = font.render(f"Однажды я посетил конференцию,{''}", True, (255, 255, 255))
    knopka_32_text = font.render(f"на которой рассказывали о школе CapEducation.{''}", True, (255, 255, 255))
    knopka_33_text = font.render(f"Меня заинтересовало обучение программированию и проекты учеников, {''}", True,(255, 255, 255))
    knopka_34_text = font.render(f"поэтому я решил начать обучение.{''}", True, (255, 255, 255))

    knopka_41_text = font.render(f"Моим ментором является Тамила.{''}", True, (255, 255, 255))
    knopka_42_text = font.render(f"Она очень добрая, всегда помогает с вопросами,{''}", True, (255, 255, 255))
    knopka_43_text = font.render(f"также она делает уроки интересными  {''}", True, (255, 255, 255))
    knopka_44_text = font.render(f"благодаря различным интерактивным заданиям.{''}", True, (255, 255, 255))

    knopka_51_text = font.render(f"Путь А → Б:{''}", True, (255, 255, 255))
    knopka_52_text = font.render(f"А:{''}", True, (255, 255, 255))
    knopka_53_text = font.render(f"Не умел создавать игры и программы  {''}", True, (255, 255, 255))
    knopka_54_text = font.render(f"Б:{''}", True, (255, 255, 255))
    knopka_55_text = font.render(f"Изучил Python и PyGame.{''}", True, (255, 255, 255))
    knopka_56_text = font.render(f"Создал собственную игру на подобие Гугл динозаврика.{''}", True, (255, 255, 255))

    knopka_61_text = font.render(f"Лучшие работы:{''}", True, (255, 255, 255))
    knopka_62_text = font.render(f"Лучшие работы:{''}", True, (255, 255, 255))
    knopka_63_text = font.render(f"Лучшие работы:{''}", True, (255, 255, 255))
    knopka_64_text = font.render(f"Лучшие работы:{''}", True, (255, 255, 255))

    knopka_71_text = font.render(f"Моё хобби это коллекционирование монет,{''}", True, (255, 255, 255))
    knopka_72_text = font.render(f"я занимаюсь эти несколько лет {''}", True, (255, 255, 255))
    knopka_73_text = font.render(f"и уже имею редкие экземпляры монет.{''}", True, (255, 255, 255))
    knopka_74_text = font.render(f"Также по выходным я играю в теннис{''}", True, (255, 255, 255))

    knopka_8_text = font.render(f"https://github.com/nursultan-nazarbek{''}", True, (255, 255, 255))

    o_knopke1_text = font.render(f"Кто я: {''}", True, (255, 255, 255))
    o_knopke2_text = font.render(f"Цель: {''}", True, (255, 255, 255))
    o_knopke3_text = font.render(f"Как попал в школу: {''}", True, (255, 255, 255))
    o_knopke4_text = font.render(f"Мой ментор: {''}", True, (255, 255, 255))

    o_knopke5_text = font.render(f"Путь А → Б: {''}", True, (255, 255, 255))
    o_knopke6_text = font.render(f"Лучшие работы: {''}", True, (255, 255, 255))
    o_knopke7_text = font.render(f"Моё хобби: {''}", True, (255, 255, 255))
    o_knopke8_text = font.render(f"Мой GitHub {''}", True, (255, 255, 255))

    dino1_text = font.render(f"{'Dino Game'}", True, (255, 255, 255))
    dino2_text = font.render(f"{'Создана на Python с использованием Pygame.'}", True, (255, 255, 255))
    dino3_text = font.render(f"{'В игре есть прыжки, препятствия и счёт.'}", True, (255, 255, 255))
    dino4_text = font.render(f"{'Это одна из моих первых полноценных игр.'}", True, (255, 255, 255))
    dino5_text = font.render(f"{'Во время разработки я изучил'}", True, (255, 255, 255))
    dino6_text = font.render(f"{'основы создания игр и работу с графикой.'}", True, (255, 255, 255))

    piezo1_text = font.render(f"{'Пьезо-плитка'}", True, (255, 255, 255))
    piezo2_text = font.render(f"{'Проект демонстрирует получение'}", True, (255, 255, 255))
    piezo3_text = font.render(f"{'электричества при нажатии на плитку.'}", True, (255, 255, 255))
    piezo4_text = font.render(f"{'Преобразования механической энергии'}", True, (255, 255, 255))
    piezo41_text = font.render(f"{'в электрическую.'}", True, (255, 255, 255))
    piezo5_text = font.render(f"{'Во время разработки я изучил'}", True, (255, 255, 255))
    piezo6_text = font.render(f"{'Плитка была собрана '}", True, (255, 255, 255))
    piezo61_text = font.render(f"{'протестирована самостоятельно.'}", True, (255, 255, 255))
    if ekran == 1 or ekran == 2:
        win.blit(obuchenie_text, (20, 20))
        win.blit(obuchenie1_text, (20, 50))
        win.blit(obuchenie2_text, (20, 80))
        win.blit(obuchenie3_text, (20, 110))
        win.blit(obuchenie4_text, (20, 140))
        win.blit(obuchenie5_text, (20, 170))
        win.blit(obuchenie6_text, (20, 210))
    if ekran == 3:
        win.blit(obuchenie5_text, (20, 20))
        win.blit(foto_dino_img, (150, 70))
        win.blit(okno2_img, (-270, 200))
        win.blit(dino1_text, (60, 350))
        win.blit(dino2_text, (60, 380))
        win.blit(dino3_text, (60, 410))
        win.blit(dino4_text, (60, 440))
        win.blit(dino5_text, (60, 470))
        win.blit(dino6_text, (60, 500))
        win.blit(foto_piezo_img, (700, 70))
        win.blit(okno2_img, (310, 200))
        win.blit(piezo1_text, (640, 350))
        win.blit(piezo2_text, (640, 380))
        win.blit(piezo3_text, (640, 410))
        win.blit(piezo4_text, (640, 440))
        win.blit(piezo41_text, (640, 470))
        win.blit(piezo6_text, (640, 500))
        win.blit(piezo61_text, (640, 530))
    if ekran == 1:
        win.blit(red_redit_img, (400,250))
        win.blit(blue_redit_img, (600,250))
        win.blit(green_redit_img, (800, 250))
        win.blit(orange_redit_img, (1000, 250))
        win.blit(o_knopke1_text, (420, 220))
        win.blit(o_knopke2_text, (620, 220))
        win.blit(o_knopke3_text, (750, 220))
        win.blit(o_knopke4_text, (980, 220))
    if ekran == 2:
        win.blit(white_redit_img, (400,250))
        win.blit(black_redit_img, (600,250))
        win.blit(feol_redit_img, (800, 250))
        win.blit(yel_redit_img, (1000, 250))
        win.blit(o_knopke5_text, (390, 220))
        win.blit(o_knopke6_text, (560, 220))
        win.blit(o_knopke7_text, (780, 220))
        win.blit(o_knopke8_text, (980, 220))
    pygame.display.update()
pygame.quit()