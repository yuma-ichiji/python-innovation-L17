#へびげーむ
import pyxel
import time
import random

# 画面サイズ
W = 160
H = 120
CELL = 8  # 1マスの大きさ（8x8）
score=0
speed=0.6
esahennsuu=0

# グリッドのマス数
GRID_W = W // CELL  # 20
GRID_H = H // CELL  # 15

# スネークの初期状態（マス単位で管理）zS
snake = [(10, 7), (9, 7), (8, 7)]  # (x, y) のタプルのリスト
dx = 1  # 移動方向（x）
dy = 0  # 移動方向（y）

# エサ
food = (random.randrange(GRID_W),random.randrange(GRID_H))
growth_food=(random.randrange(GRID_W),random.randrange(GRID_H))
# ゲーム状態
game_over = False

# 移動のスピード調整用
last_move_time = speed

def reset_game():
    global snake, dx, dy
    global score, speed, game_over
    global last_move_time

    # ヘビを初期位置に戻す
    snake = [(10, 7), (9, 7), (8, 7)]

    # 移動方向を初期化
    dx = 1
    dy = 0

    # スコアとスピードを初期化
    score = 0
    speed = 0.6

    # ゲームオーバーを解除
    game_over = False

    # 移動時間をリセット
    last_move_time = time.time()

    # エサを新しく配置
    place_food()
    place_growth_food()

def place_food():
    global food
    while True:
        x = random.randrange(GRID_W)
        y = random.randrange(GRID_H)
        if (x, y) not in snake and (x,y) !=growth_food:
            food = (x, y)
            break

def place_growth_food():
    global growth_food

    while True:
        x = random.randrange(GRID_W)
        y = random.randrange(GRID_H)

        if (x, y) not in snake and (x, y) != food:
            growth_food = (x, y)
            break

def update():
    global score
    global speed
    global esahennsuu
    global dx, dy, last_move_time, game_over

    if game_over:
        if pyxel.btnp(pyxel.KEY_R):
            reset_game()
        return

    # 方向転換（逆走は不可にしている）
    if pyxel.btnp(pyxel.KEY_LEFT) and dx != 1:
        dx, dy = -1, 0
    if pyxel.btnp(pyxel.KEY_RIGHT) and dx != -1:
        dx, dy = 1, 0
    if pyxel.btnp(pyxel.KEY_UP) and dy != 1:
        dx, dy = 0, -1
    if pyxel.btnp(pyxel.KEY_DOWN) and dy != -1:
        dx, dy = 0, 1

    now = time.time()

    # 0.2秒毎に1マス進む
    if now - last_move_time < speed:
        return
    
    last_move_time = now

    # 新しい頭の位置
    head_x, head_y = snake[0]
    new_x = head_x + dx
    new_y = head_y + dy

    # 壁にぶつかったらゲームオーバー
    if new_x < 0 or new_x >= GRID_W or new_y < 0 or new_y >= GRID_H:
        game_over = True
        return

    # 自分の体にぶつかったらゲームオーバー
    if (new_x, new_y) in snake:
        game_over = True
        return

    # 頭を先頭に追加
    snake.insert(0, (new_x, new_y))
    # エサを食べたかどうか
    if (new_x, new_y) == food:
        # 体を伸ばす
        place_food()
        score+=1
        speed-=0.02

    elif (new_x, new_y) == growth_food:
        place_growth_food()
    # snake.pop()をしないので体が1節増える

    else:
        # 何も食べていないので、しっぽを削除して長さを保つ
        snake.pop()

def draw():
    pyxel.cls(0)

    # エサの描画
    fx, fy = food
    pyxel.rect(fx * CELL, fy * CELL, CELL, CELL, 8)
    # 特別な果物の描画（紫色）
    gx, gy = growth_food
    pyxel.rect(gx * CELL, gy * CELL, CELL, CELL, 2)
    # スネークの描画
    for i, (x, y) in enumerate(snake):
        color = 11 if i ==  0 else 6  # 頭だけ色を変える
        pyxel.rect(x * CELL, y * CELL, CELL, CELL, color)
    pyxel.text(1,1,f"SCORE:{score}",7)
    if game_over:
        pyxel.text(60,60,"GAME OVER",8)
        pyxel.text(63, 70, "PRESS R", 7)

# ゲーム開始
pyxel.init(W, H, title="蛇ゲーム")
pyxel.run(update, draw)