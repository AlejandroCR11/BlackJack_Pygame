import pygame
import random
import sys
from openpyxl import Workbook

pygame.init()

# Definimos el tamaño de la ventana y el reloj
screen = pygame.display.set_mode((700, 600))
clock = pygame.time.Clock()

# Cargamos las imágenes de las cartas y el fondo
card_images = []
for i in range(1, 14):
    card_images.append(pygame.image.load(f"cards/{i}_of_clubs.png"))
    card_images.append(pygame.image.load(f"cards/{i}_of_diamonds.png"))
    card_images.append(pygame.image.load(f"cards/{i}_of_hearts.png"))
    card_images.append(pygame.image.load(f"cards/{i}_of_spades.png"))
    card_back = pygame.image.load("cards/card_back.png")
background = pygame.image.load("background.jpg")


# Definimos los colores y las fuentes
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
font = pygame.font.SysFont("Arial", 28)
big_font = pygame.font.SysFont("Arial", 64)

# Definimos las posiciones de las cartas y los botones
player_pos = (100, 400)
dealer_pos = (100, 100)
hit_pos = (600, 450)
stand_pos = (600, 500)
restart_pos = (600, 550)

# Definimos la posición de la barra de dinero y el botón de apuesta
money_bar_pos = (500, 50)
bet_button_pos = (500, 100)

# Dinero inicial del jugador
money = 100

# Definimos la fuente para el texto
d_font = pygame.font.SysFont("Arial", 18)

def draw_money_bar(money):
    money_text = d_font.render(f"Dinero: ${money}", True, WHITE)
    screen.blit(money_text, money_bar_pos)

def draw_bet_button():
    pygame.draw.rect(screen, (0, 150, 150), (bet_button_pos[0], bet_button_pos[1], 100, 40))
    text_surface = d_font.render("Apostar $5", True, WHITE)
    text_rect = text_surface.get_rect()
    text_rect.center = (bet_button_pos[0] + 50, bet_button_pos[1] + 20)
    screen.blit(text_surface, text_rect)


# Definimos una clase para representar una mano de cartas
class Hand:
    def __init__(self):
        self.cards = []
        self.total = 0
        self.aces = 0

    def add_card(self, card):
        self.cards.append(card)
        self.total += card.value
        if card.value == 11:
            self.aces += 1

    def adjust_for_ace(self):
        while self.total > 21 and self.aces > 0:
            self.total -= 10
            self.aces -= 1

    def draw(self, pos):
        x, y = pos
        for card in self.cards:
            card.draw((x, y))
            x += 50

# Definimos una clase para representar una carta
class Card:
    def __init__(self, image, rank):
        self.image = image
        self.rank = rank
        self.value = min(rank, 10)  # El valor es al menos 1 y máximo 10 para J, Q, K

    def draw(self, pos):
        screen.blit(self.image, pos)

# Definimos una función para crear una baraja de cartas
def create_deck():
    deck = []
    for suit in ['clubs', 'diamonds', 'hearts', 'spades']:
        for rank in range(1, 14):
            image = pygame.image.load(f"cards/{rank}_of_{suit}.png")
            card = Card(image, rank)
            deck.append(card)
    return deck

# Definimos una función para barajar la baraja
def shuffle_deck(deck):
    random.shuffle(deck)

# Definimos una función para repartir una carta de la baraja a una mano
def deal_card(deck, hand):
    card = deck.pop()
    hand.add_card(card)
          

# Definimos una función para dibujar un botón con texto
def draw_button(pos, text, color):
    x, y = pos
    pygame.draw.rect(screen, color, (x, y, 100, 40))
    text_surface = font.render(text, True, WHITE)
    text_rect = text_surface.get_rect()
    text_rect.center = (x + 50, y + 20)
    screen.blit(text_surface, text_rect)

# Definimos una función para comprobar si el cursor está sobre un botón
def is_over_button(pos, mouse_pos):
    x, y = pos
    mx, my = mouse_pos
    return x < mx < x + 100 and y < my < y + 40

# Función para finalizar el juego
def quit_game():
    pygame.quit()
    sys.exit()

# Función para mostrar el registro de resultados
def show_results(total_rounds, total_wins, total_losses, total_ties):
    results_screen = pygame.display.set_mode((400, 300))

    total_rounds_text = font.render(f"Total de rondas jugadas: {total_rounds}", True, WHITE)
    total_wins_text = font.render(f"Total de rondas ganadas: {total_wins}", True, WHITE)
    total_losses_text = font.render(f"Total de rondas perdidas: {total_losses}", True, WHITE)
    total_ties_text = font.render(f"Total de rondas empatadas: {total_ties}", True, WHITE)

    close_button_pos = (150, 250)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit_game()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                if is_over_button(close_button_pos, mouse_pos):
                    quit_game()

        results_screen.fill(BLACK)
        results_screen.blit(total_rounds_text, (50, 50))
        results_screen.blit(total_wins_text, (50, 90))
        results_screen.blit(total_losses_text, (50, 130))
        results_screen.blit(total_ties_text, (50, 170))
        draw_button(close_button_pos, "Cerrar", RED)

        pygame.display.update()

# Creamos la baraja, la mano del jugador y la mano del crupier
deck = create_deck()
shuffle_deck(deck)
player_hand = Hand()
dealer_hand = Hand()

# Repartimos dos cartas al jugador y al crupier
deal_card(deck, player_hand)
deal_card(deck, dealer_hand)
deal_card(deck, player_hand)
deal_card(deck, dealer_hand)

# Ajustamos el valor de los ases si es necesario
player_hand.adjust_for_ace()
dealer_hand.adjust_for_ace()

# Definimos algunas variables de estado
game_over = False
player_turn = True
player_bust = False
dealer_bust = False
player_win = False
dealer_win = False
tie = False

# Definimos una variable para el número de rondas
rounds = 1


# Resultados totales
total_wins = 1
total_losses = 1
total_ties = 1


# conteo de cartas
def contar_cartas(mano):
    conteo = 0
    for carta in mano.cards:
        if 2 <= carta.value <= 6:
            conteo += 1
        elif 10 <= carta.value <= 11:
            conteo -= 1
    return conteo

# Definimos la variable 'running' al principio
running = True

# Bucle principal del juego
while running:
    conteo_cartas = 0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            if not game_over and player_turn:
                if is_over_button(hit_pos, mouse_pos):
                    deal_card(deck, player_hand)
                    player_hand.adjust_for_ace()

                    if player_hand.total == 21:  # Verifica si tienes un blackjack
                        player_win = True
                        total_wins += 1
                        game_over = True
                    elif player_hand.total > 21:
                        player_bust = True
                        total_losses += 1
                        game_over = True
                elif is_over_button(stand_pos, mouse_pos):
                    player_turn = False
            elif game_over and is_over_button(restart_pos, mouse_pos):
                rounds += 1
                deck = create_deck()
                shuffle_deck(deck)
                player_hand = Hand()
                dealer_hand = Hand()
                deal_card(deck, player_hand)
                deal_card(deck, dealer_hand)
                deal_card(deck, player_hand)
                deal_card(deck, dealer_hand)
                player_hand.adjust_for_ace()
                dealer_hand.adjust_for_ace()
                game_over = False
                player_turn = True
                player_bust = False
                dealer_bust = False
                player_win = False
                dealer_win = False
                tie = False

    if not game_over and not player_turn:
        while dealer_hand.total < 17:
            deal_card(deck, dealer_hand)
            dealer_hand.adjust_for_ace()
        if dealer_hand.total > 21:
            dealer_bust = True
            total_wins += 1
            game_over = True
        else:
            if player_hand.total == 21:  # Verifica si tienes un blackjack
                player_win = True
                total_wins += 1
            elif player_hand.total > dealer_hand.total:
                player_win = True
                total_wins += 1
            elif dealer_hand.total > player_hand.total:
                dealer_win = True
                total_losses += 1
            else:
                tie = True
                total_ties += 1
            game_over = True
        
    

    # Dibujamos el fondo, las cartas y los botones en la pantalla
    screen.blit(background, (0, 0))
    player_hand.draw(player_pos)
    dealer_hand.draw(dealer_pos)
    draw_button(hit_pos, "Pedir", "#696969")
    
    draw_button(stand_pos, "Plantarse", "#696969")
    if game_over:
        draw_button(restart_pos, "Reiniciar", "#696969")

    # Mostramos el número de rondas en la pantalla con el tamaño y ubicación personalizados
    round_font = pygame.font.SysFont("Arial", 36)
    round_text = round_font.render(f"Ronda {rounds}", True, WHITE)
    round_text_rect = round_text.get_rect()
    round_text_rect.center = (400, 50)

    player_text = font.render(f"Jugador: {player_hand.total}", True, "#1E90FF")
    dealer_text = font.render(f"Crupier: {dealer_hand.total}", True, "#1E90FF")

    Wins_text = font.render(f"Ganadas:{total_wins}", True, "#32CD32")
    lose_text = font.render(f"Pertidas:{total_losses}", True, "#B22222")
    tine_text = font.render(f"Empates:{total_ties}",True, "#FFD700")
    screen.blit(Wins_text, (550, 150))
    screen.blit(lose_text, (550, 190))
    screen.blit(tine_text, (550, 230))

    conteo_cartas = contar_cartas(player_hand)
    count_text = font.render(f"Conteo de Cartas: {conteo_cartas}", True, WHITE)
    screen.blit(count_text, (400, 400))


    if game_over:
        if player_win:
            message = "¡Ganaste!"
        elif dealer_win:
            message = "Crupier Ganó"
        elif player_bust:
            message = "Te Pasaste De 21"
        elif dealer_bust:
            message = "El Crupier se Pasó De 21"
        else:
            message = "Empate"

        message_font = pygame.font.SysFont("Arial", 48)
        message_text = message_font.render(message, True, WHITE)
        message_rect = message_text.get_rect()
        message_rect.center = (350, 300)

        screen.blit(message_text, message_rect)

    # Dibujamos los textos en pantalla
    screen.blit(round_text, round_text_rect)
    screen.blit(player_text, (80, 500))
    screen.blit(dealer_text, (80, 30))

    #button=draw_button((300, 550), "Finalizar Juego", "#696969",)

    draw_money_bar(money)
    draw_bet_button() 


    #sistema de dinero
    draw_button
    

    
    #Base de datos Excel
    book = Workbook()
    sheet = book.active
    
    total_total = total_wins + total_losses + total_ties   

    sheet['B2'] = total_wins
    sheet['B3'] = total_losses
    sheet['B4'] = total_ties

    sheet['A2'] = 'Ganadas' 
    sheet['A3'] = 'Perdidas' 
    sheet['A4'] = 'Empates' 

    sheet['B5'] = total_total

    sheet['C2'] = total_wins / total_total
    sheet['C3'] = total_losses / total_total
    sheet['C4'] = total_ties / total_total

    book.save('21_datos.xlsx')
        

    pygame.display.flip()

pygame.quit()

