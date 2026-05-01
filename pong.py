import pygame
from pygame.locals import *
from sys import exit

pygame.init()

largura = 840
altura = 680

x_jogador = 50
y_jogador = 50

x_inimigo = 770
y_inimigo = 0

x_projetil = (400)
y_projetil = (50)

velocidade_x_bola = 5
velocidade_y_bola = 5

pontos_jogador = 0
pontos_inimigo = 0
fonte = pygame.font.SysFont('arial', 40, True, False)

tela = pygame.display.set_mode((largura,altura))
pygame.display.set_caption('PONG')

relogio = pygame.time.Clock() 

while True:
    relogio.tick(60)
    tela.fill((0,0,0))

    mensagem_jogador = {pontos_jogador}
    mensagem_inimigo = {pontos_inimigo}
    
    texto_jogador = fonte.render(f"{pontos_jogador}", False, (255, 255, 255))
    texto_inimigo = fonte.render(f"{pontos_inimigo}", False, (255, 255, 255))



    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()
    #movimento jogador
    keys = pygame.key.get_pressed()
    if keys[K_w] and y_jogador > 0:
        y_jogador -= 5
    if keys[K_s] and y_jogador < altura - 70:
        y_jogador += 5

    #criação das variaveis
    jogador = pygame.draw.rect(tela, (255,255,255), (x_jogador,y_jogador, 20,70))
    inimigo = pygame.draw.rect(tela, (255,255,255), (x_inimigo,y_inimigo, 20, 70))
    projetil = pygame.draw.rect(tela, (255,255,255), (x_projetil, y_projetil, 30,30))

    pygame.draw.rect(tela, (169,169,169), ((largura/2),0 , 10,70))
    pygame.draw.rect(tela, (169,169,169), ((largura/2),80 , 10,70))
    pygame.draw.rect(tela, (169,169,169), ((largura/2),160 , 10,70))
    pygame.draw.rect(tela, (169,169,169), ((largura/2),240 , 10,70))
    pygame.draw.rect(tela, (169,169,169), ((largura/2),320 , 10,70))
    pygame.draw.rect(tela, (169,169,169), ((largura/2),400 , 10,70))
    pygame.draw.rect(tela, (169,169,169), ((largura/2),480 , 10,70))
    pygame.draw.rect(tela, (169,169,169), ((largura/2),560 , 10,70))
    pygame.draw.rect(tela, (169,169,169), ((largura/2),640 , 10,70))



    

    #movimento da bola
    x_projetil += velocidade_x_bola
    y_projetil += velocidade_y_bola

    #movimento do inimigo
    if y_inimigo + 35 < y_projetil:
        y_inimigo += 4
    elif y_inimigo + 35 > y_projetil:
        y_inimigo -= 4

#    if y_inimigo >= altura or y_inimigo <= -1:
#       y_inimigo = y_inimigo = 0
    
    #caso a bola sai da tela ela volta ao meio
    #ponto inimigo
    if x_projetil < 0:
        x_projetil, y_projetil = largura/2, altura/2
        velocidade_x_bola *= -1
        pontos_inimigo += 1
    #ponto jogador
    if x_projetil > largura:
        x_projetil, y_projetil = largura/2, altura/2
        velocidade_x_bola *= -1
        pontos_jogador += 1

    #faz a bola quicar nas extremidades inferiores e superiores
    if y_projetil <= 0 or y_projetil >= altura - 30:
        velocidade_y_bola *= -1

    #colisão bola
    if projetil.colliderect(jogador):
        velocidade_x_bola = abs(velocidade_x_bola) # vai para a direita
        x_projetil = x_jogador + 20 # Tira a bola de dentro do jogador

    if projetil.colliderect(inimigo):
        velocidade_x_bola = -abs(velocidade_x_bola) # vai para a esquerda
        x_projetil = x_inimigo - 30 # Tira a bola de dentro do inimigo


    tela.blit(texto_jogador,(100,100))
    tela.blit(texto_inimigo,(700,100))
    pygame.display.flip()