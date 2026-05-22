import pygame
import random



## 점수판 클래스
class ScoreBoard:
    # init : 점수판 위치, 초기 점수, 점수판 이미지 설정
    def __init__(self, color):
        self.color = color
        
        # 팀에 따라 점수판 이미지, 위치 설정
        if self.color == 'red':
            #### 201206 수정
            self.img = pygame.image.load('img_score_red2.png').convert_alpha()
            self.x = -7
            self.y = 150
        else:
            #### 201206 수정
            self.img = pygame.image.load('img_score_blue2.png').convert_alpha()
            self.ix, self.iy = self.img.get_size()
            self.x = 1600 - (self.ix - 7)
            self.y = 150

        #### 201206 추가
        # 이미지 사이즈 저장
        self.get_board_size()

        # 초기 점수 0으로 설정
        self.score = 0

    # 점수 set
    def set_score(self, score):
        self.score += score 

    # 점수 get
    def get_score(self):
        return self.score
    
    # 점수판 위치 설정
    def set_location(self, x, y):
        self.x = x
        self.y = y
    
    # 점수판 위치 가져오기
    def get_img_location(self):
        return self.x, self.y

    #### 201206 수정
    # 점수판 크기 get
    def get_board_size(self):
        self.board_w, self.board_h = self.img.get_size()
        return self.board_w, self.board_h
    
    # 점수판 그리기
    def show(self, screen):
        # 점수판 그리기
        screen.blit(self.img, (self.x, self.y))

        #### 201206 수정
        # 점수 그리기
        font = pygame.font.SysFont("arial", 50, True, False)
        myScore = font.render(str(self.score), True, (255, 255, 255))
        text_x = (len(str(self.score)) - 1) * 10
        if self.color == 'red':
            screen.blit(myScore, (90 - text_x, 300))
        else:
            screen.blit(myScore, (self.x + (100 - text_x) , 300))

## 카드 클래스
class WordCard:
    # 위치(x, y), 단어, 카드 색
    def __init__(self, x, y, word, color):
        self.x = x
        self.y = y
        self.word = word

        self.color = color
        self.set_card_img()

    # 카드 이미지 
    def set_card_img(self):
        if self.color == "red":
            self.card_img = pygame.image.load('img_card_red.png').convert_alpha()
        else:
            self.card_img = pygame.image.load('img_card_blue.png').convert_alpha()
        
        #### 201206 수정 : 글자 크기
        # 단어 세팅
        font = pygame.font.SysFont("arial", 16, True, False)
        self.my_word = font.render(str(self.word), True, (255, 255, 255))

        #### 201206 추가
        # 카드 이미지 크기 구하기
        self.card_w, self.card_h = self.card_img.get_size()

    # 단어 설정
    def set_word(self, word):
        self.word = word
    
    # 단어 획득
    def get_word(self):
        return self.word

    # 카드 색 변경
    def change_color(self, color):
        if self.color == "red":
            self.color = "blue"
        else:
            self.color = "red"

        self.set_card_img()
    
    # 카드 디스플레이
    def show(self, screen):
        screen.blit(self.card_img, (self.x, self.y))
        #### 201206 추가 / 수정 
        # 단어 위치 설정
        # 글자 길이 구하기
        self.word_length = len(self.word)
        screen.blit(self.my_word, (self.x + (self.card_w / self.word_length), self.y + (self.card_h / 3)))

######################  클래스 선언 영역 끝 ######################

## 1. 게임 초기화
pygame.init()   


## 2. 게임창 옵션 설정
# 창 크기 설정
screen_size = [1600, 950]
screen = pygame.display.set_mode(screen_size)
img_background = pygame.image.load('img_background.png')
screen.blit(img_background, (0, 0))

## 3. 게임 내 필요한 설정
# 3-1. 판 개수 설정
# 개수 보드 이미지 가져오기
img_board = pygame.image.load('img_card_num.png').convert_alpha()
# 개수 보드 이미지 크기 가져오기
img_board_w, img_board_h = img_board.get_size()
# 위치 설정
# x = (창의 width / 2) - (이미지 width / 2)
# y = 20
img_board_x = (screen_size[0] / 2) - (img_board_w / 2)
img_board_y = 15

# 3-2. 타이머 설정
# 타이머 이미지 가져오기
img_timer = pygame.image.load('img_timer.png').convert_alpha()
# 위치 설정
img_timer_x, img_timer_y = 1320, 20


#TXT에 있는 단어 랜덤 가져오기
useWordList = []
def get_sentence():
    f = open('sentences.txt').read()
    sentences = f.split('\n')
    while True:
        sentence = random.choice(sentences)
        if sentence not in useWordList:
            useWordList.append(sentence)
            break
    return sentence

# 3-2. 카드 세팅
# 1) 카드들을 관리할 리스트 선언
Game = True

# 2) 96개의 카드들에 위치, 색, 단어 지정
# 한 줄에 12개, 총 8줄 / 왼쪽 6개는 빨간색, 오른쪽 6개는 파란색
# 해당 줄 첫 카드의 x위치는 점수판 width + 20
# 그 다음 카드부터 x위치는 앞 x카드 위치 + 카드 width + margin
# 첫 줄 첫 카드의 y위치는 100
# 그다음 줄 카드부터 y위치는 앞 카드 y위치 + 카드 height + margin



# 카드 이미지 크기 가져오기
card_w, card_h =  pygame.image.load('img_card_blue.png').convert_alpha().get_size()
# 카드 배치 시 간격 조절을 위한 변수 선언
margin = 10
clock = pygame.time.Clock()

# 배경 이미지 로드
img_background = pygame.image.load('img_background.png')

# 3-3. 입력창 세팅
# 1)입력창 이미지 가져오기
img_input = pygame.image.load('img_input.png').convert_alpha()

# 2)입력창 위지 설정
# 입력창 이미지 크기 가져오기
img_input_w, img_input_h = img_input.get_size()
# x = (창의 width / 2) - (입력창 이미지 width / 2)
# y = 창의 height - 입력창 이미지 hight - 10
img_input_x = (screen_size[0] / 2) - (img_input_w / 2)
img_input_y = screen_size[1] - img_input_h - 10

#입력 TXT 그리는 함수
def draw_text(screen, msg, img_input_x, img_input_y):
        font = pygame.font.Font("C:\Windows\Fonts\Arial.ttf",  30)
        text = font.render(msg, True, (255,255,255))
        text_rect = text.get_rect(center=(img_input_x, img_input_y))
        screen.blit(text, text_rect)


#컴퓨터 타이핑 속도 초기화
com_speed = 0
pygame.mixer.music.load( "ost.mp3" )

# 음악

while Game: 
    pygame.mixer.music.play(-1)

    # 3-3. red team 점수판 셋팅
    redteam = ScoreBoard('red')
    blueteam = ScoreBoard('blue')
    useWordList = []
    # 첫 카드 위치 지정
    board_w, _ = redteam.get_board_size()
    card_x = board_w + 20
    card_y = 100

    # 첫 카드 위치 지정
    board_w, _ = redteam.get_board_size()
    card_x = board_w + 20
    card_y = 100

    # 카드 이미지 크기 가져오기
    card_w, card_h =  pygame.image.load('img_card_blue.png').convert_alpha().get_size()
    # 카드 배치 시 간격 조절을 위한 변수 선언
    margin = 10
    #카드 덱 초기화
    cardDeck = []
    # 시간 
    time_num = 0
    # 시작 이벤트
    # 시작 화면 : 난이도 선택
    img_result = pygame.image.load('img_start.png').convert_alpha()
    img_start_w, img_start_h = img_result.get_size()
    #카드 덱 세팅
    red_num = 0
    blue_num = 0
    for i in range(8):
        for j in range(12):
            if j < 6:
                cardDeck.append(WordCard(card_x, card_y, get_sentence(), "red"))
                red_num = red_num + 1
            else:
                cardDeck.append(WordCard(card_x, card_y, get_sentence(), "blue"))
                blue_num = blue_num + 1
            card_x = card_x + card_w + margin
        card_x = board_w + 20
        card_y = card_y + card_h + margin
    counter, text = 60, '60'.rjust(3)


    # input 텍스트 
    input_text=''
    back_text = False

    # display 되는 time
    # gametime = 100
    
    isPlay = True
    TotalPaly = True
    img_background = pygame.image.load('img_background.png')
    screen.blit(img_background, (0, 0))
    while isPlay and TotalPaly:
        
        screen.blit(img_result, (screen_size[0] / 2 - img_start_w / 2 , screen_size[1] / 2 - img_start_h / 2))
        
        # FPS 설정
        clock.tick(60) #1초에 60번 while문을 돌게함
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                TotalPaly = False
                Game = False
            elif event.type == pygame.MOUSEBUTTONUP:
                x,y = pygame.mouse.get_pos()
                if(x >= 635 and y >= 452 and x <= 702 and y <= 517): #난이도 하
                    com_speed = 300
                    isPlay = False

                elif (x >= 772 and y >= 451 and x <= 843 and y <= 523): #난이도 중
                    com_speed = 200
                    isPlay = False

                elif (x >= 917 and y >= 454 and x <= 988 and y <= 520): # 난이도 상
                    com_speed = 100
                    isPlay = False

                    
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    isPlay = False
        pygame.display.flip()

    ## 4. 메인 이벤트
    img_background = pygame.image.load('img_background.png')
    screen.blit(img_background, (0, 0))

    gametime_tick = 10000
    gametime = int(gametime_tick / 100)

    isPlay = True
    while isPlay and TotalPaly:
        if time_num == gametime_tick :
            isPlay = False
        time_num += 1
        clock.tick(60) #1초에 60번 while문을 돌게함

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                TotalPaly = False
                Game = False
            elif event.type == pygame.MOUSEBUTTONUP:
                x,y = pygame.mouse.get_pos()
                # position of input box
                if(x>=50 and x<=650 and y>=250 and y<=300):
                    isPlay = True
                    input_text = ''
                
            if event.type == pygame.USEREVENT: 
                counter -= 1
                text = str(counter).rjust(3)
                
            
            elif event.type == pygame.KEYDOWN:
                if isPlay:
                    if event.key == pygame.K_RETURN:
                        for i in range(len(cardDeck)):
                            if cardDeck[i].word == input_text and cardDeck[i].color == 'blue':
                                cardDeck[i].color = 'red'
                                cardDeck[i].word  =  get_sentence()
                                cardDeck[i].set_card_img()
                                redteam.set_score(10)
                                red_num += 1
                                blue_num -= 1
                        input_text = ""
                    
                    elif event.key == pygame.K_BACKSPACE:
                        back_text = True
                    else:
                        try:
                            if len(input_text) < 15:
                                input_text += event.unicode
                        except:
                            pass
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_BACKSPACE:
                    back_text = False
                    
        if back_text == True :
            if len(input_text) > 0 and time_num % 4 == 0:
                input_text = input_text[:-1]



        # 컴퓨터 
        if (time_num % com_speed == 0 and time_num != 0):
            comList = []
            for i in range(len(cardDeck)):
                if cardDeck[i].color == 'red':
                    comList.append(cardDeck[i])
            if(len(comList) != 0):        
                comRandom = random.choice(comList)
                comRandom.color = 'blue'
                comRandom.word = get_sentence()
                blueteam.set_score(10)
                comRandom.set_card_img()
                red_num -= 1
                blue_num += 1

        #레드 판이 0개가 되거나 블루 판이 0개가 되면 게임 종료
        if red_num == 0 or blue_num == 0:
            isPlay = False

        
        # 카드 개수 판 그리기
        screen.blit(img_board, (img_board_x, img_board_y))
        # 카드 개 수 그리기 (레드)
        font = pygame.font.Font("C:\Windows\Fonts\Arial.ttf",  30)
        text = font.render(str(red_num), True, (0,0,0))
        text_rect = text.get_rect(center=(img_board_x + 100, img_board_y + 40))
        screen.blit(text, text_rect)

        # 카드 개 수 그리기 (블루)
        text = font.render(str(blue_num), True, (0,0,0))
        text_rect = text.get_rect(center=(img_board_x + 230, img_board_y + 40))
        screen.blit(text, text_rect)

        # 타이머 그리기
        screen.blit(img_timer, (img_timer_x, img_timer_y))
        if(time_num % 100 == 0):
            gametime -= 1
        text = font.render(str(gametime), True, (0,0,0))
        text_rect = text.get_rect(center=(img_timer_x + 100, img_timer_y + 35))
        screen.blit(text, text_rect)
        
        # 점수판 그리기
        redteam.show(screen)
        blueteam.show(screen)

                
        # 카드 그리기
        for i in range(0, len(cardDeck)):
            cardDeck[i].show(screen)

        # 입력창 그리기
        screen.blit(img_input, (img_input_x, img_input_y))
        draw_text(screen, input_text, img_input_x + 180, img_input_y + 30)

        ## 4-5. 업데이트
        pygame.display.flip()

    #### 201206 추가

    img_result = pygame.image.load('img_start.png').convert_alpha()
    img_start_w, img_start_h = img_result.get_size()

    isPlay = True
    while isPlay and TotalPaly:
        # FqPS 설정
        clock.tick(60) #1초에 60번 while문을 돌게함
        # 승패 화면
        if redteam.get_score() > blueteam.get_score():
            img_result = pygame.image.load('img_win2.png').convert_alpha()
        elif redteam.get_score() < blueteam.get_score():
            img_result = pygame.image.load('img_lose2.png').convert_alpha()
        else:
            img_result = pygame.image.load('img_draw2.png').convert_alpha()
            
        img_result_w, img_result_h = img_result.get_size()
        screen.blit(img_result, (screen_size[0] / 2 - img_result_w / 2 , screen_size[1] / 2 - img_result_h / 2))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                TotalPaly = False
                Game = False
            elif event.type == pygame.MOUSEBUTTONUP:
                x,y = pygame.mouse.get_pos()
                if(x >= 670 and y >= 492 and x <= 779 and y <= 527): 
                    isPlay = False
                elif (x >= 825 and y >= 491 and x <= 934 and y <= 527): 
                    Game = False
                    isPlay = False 

        pygame.display.flip()

pygame.mixer.music.stop()

## 5. 게임 종료
pygame.quit()