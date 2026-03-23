

import pygame
import numpy as np
import sys
import math
import random
import traceback

# ─────────────────────────────────────────────────────────
#  Inicializacion segura
# ─────────────────────────────────────────────────────────
try:
    pygame.init()
except Exception as e:
    print(f"ERROR al iniciar pygame: {e}")
    input("Presiona ENTER para cerrar...")
    sys.exit(100)

W, H = 1100, 720
FPS  = 60

try:
    surf = pygame.display.set_mode((W, H))
    pygame.display.set_caption("Matrices en Accion")
except Exception as e:
    print(f"ERROR al crear ventana: {e}")
    input("Presiona ENTER para cerrar...")
    sys.exit(1)

#  Colores

BG     = ( 15,  15,  22)
PANEL  = ( 28,  28,  45)
CARD   = ( 38,  38,  58)
WHITE  = (230, 228, 218)
GRAY   = (110, 108, 130)
LIGHT  = (185, 183, 170)
BLUE   = ( 55, 138, 221)
TEAL   = ( 29, 158, 117)
AMBER  = (239, 159,  39)
CORAL  = (216,  90,  48)
PURPLE = (127, 119, 221)
PINK   = (212,  83, 126)
GREEN  = ( 99, 153,  34)
RED    = (226,  75,  74)


#  Datos educativos

MATRIX_TYPES = [
    "Identidad", "Escalar", "Rotacion",
    "Reflexion", "Proyeccion", "Cizallamiento", "Diagonal",
]

NOMBRES = {
    "Identidad":     "Identidad",
    "Escalar":       "Escalar",
    "Rotacion":      "Rotacion",
    "Reflexion":     "Reflexion",
    "Proyeccion":    "Proyeccion",
    "Cizallamiento": "Cizallamiento",
    "Diagonal":      "Diagonal",
}

INFO = {
    "Identidad": {
        "color": TEAL,
        "mat":   ["[ 1   0 ]", "[ 0   1 ]"],
        "formula": "I * v = v   (nada cambia)",
        "desc": [
            "La IDENTIDAD es el neutro de la multiplicacion matricial.",
            "Cualquier vector multiplicado por I queda exactamente igual.",
            "Los ejes e1=(1,0) y e2=(0,1) no se mueven ni rotan.",
            "det(I) = 1     I^-1 = I     I es simetrica y ortogonal.",
            "Equivale al numero 1 en la aritmetica ordinaria.",
        ],
        "props": ["det = 1", "Inversa: I misma", "A * I = I * A = A"],
        "hint": "Recoge las monedas. La identidad no deforma nada.",
    },
    "Escalar": {
        "color": AMBER,
        "mat":   ["[ k   0 ]", "[ 0   k ]"],
        "formula": "S * v = k*v   (escala uniforme)",
        "desc": [
            "La ESCALAR amplifica o reduce en todas las direcciones.",
            "k > 1 agranda  |  0 < k < 1 encoge  |  k < 0 refleja.",
            "Todos los vectores mantienen su direccion original.",
            "det(S) = k^2     S^-1 = (1/k)*I     S es diagonal.",
            "Se usa en zoom, redimensionar imagenes, simulaciones.",
        ],
        "props": ["det = k^2", "Inversa: (1/k)*I", "Preserva angulos"],
        "hint": "Flechas Arriba/Abajo cambian k. Pasa la pelota por el hueco.",
    },
    "Rotacion": {
        "color": BLUE,
        "mat":   ["[ cos(t)  -sin(t) ]", "[ sin(t)   cos(t) ]"],
        "formula": "R(t)*v = v rotado t grados",
        "desc": [
            "La ROTACION gira vectores t grados alrededor del origen.",
            "No cambia la longitud del vector, preserva distancias.",
            "Las columnas son los ejes rotados: e1 -> (cos t, sin t).",
            "det(R) = 1 siempre.  R^-1 = R^T = R(-t).",
            "Se usa en graficos 3D, robotica y animacion.",
        ],
        "props": ["det = 1", "Inversa: R(-t)", "Preserva longitudes"],
        "hint": "Flechas izq/der rotan la nave. ESPACIO dispara.",
    },
    "Reflexion": {
        "color": PINK,
        "mat":   ["[ 1   0 ]", "[ 0  -1 ]"],
        "formula": "(x,y) -> (x,-y)   eje X",
        "desc": [
            "La REFLEXION invierte la posicion respecto a un eje.",
            "Eje X: (x,y) -> (x,-y)   Eje Y: (x,y) -> (-x,y).",
            "Como mirarse en un espejo: la figura se voltea.",
            "det = -1 siempre. La orientacion horaria se invierte.",
            "Refl^2 = I: reflejar dos veces vuelve al original.",
        ],
        "props": ["det = -1", "Inversa: ella misma", "Refl^2 = I"],
        "hint": "Flechas mueven la figura. ESPACIO refleja. Alcanza la estrella.",
    },
    "Proyeccion": {
        "color": CORAL,
        "mat":   ["[ 1   0 ]", "[ 0   0 ]"],
        "formula": "P*(x,y) = (x,0)   proyeccion eje X",
        "desc": [
            "La PROYECCION aplana el espacio sobre una linea o plano.",
            "Se pierde toda la informacion perpendicular al eje.",
            "Proyeccion sobre eje X: (x,y) -> (x, 0).",
            "det(P) = 0, colapsa area a cero. No es invertible.",
            "P^2 = P (idempotente): proyectar dos veces = una vez.",
        ],
        "props": ["det = 0", "No invertible", "P^2 = P (idempotente)"],
        "hint": "Flechas izq/der mueven el objeto. La sombra cae en zona naranja.",
    },
    "Cizallamiento": {
        "color": PURPLE,
        "mat":   ["[ 1   k ]", "[ 0   1 ]"],
        "formula": "(x,y) -> (x + k*y, y)",
        "desc": [
            "El CIZALLAMIENTO inclina el espacio en una direccion.",
            "Horizontal: cada fila se desplaza k veces su altura y.",
            "El eje Y se mantiene fijo; el eje X se inclina por k.",
            "det = 1 siempre, preserva areas aunque deforma angulos.",
            "Se usa en cursiva, perspectiva, fisica de fluidos.",
        ],
        "props": ["det = 1", "Preserva area", "No preserva angulos"],
        "hint": "Flechas Arriba/Abajo ajustan k. Inclina el bloque para esquivar.",
    },
    "Diagonal": {
        "color": GREEN,
        "mat":   ["[ a   0 ]", "[ 0   d ]"],
        "formula": "D*(x,y) = (a*x, d*y)",
        "desc": [
            "La DIAGONAL escala cada eje de forma independiente.",
            "Solo tiene valores en la diagonal; fuera son ceros.",
            "a escala el eje X, d escala el eje Y por separado.",
            "Los ejes coordenados son eigenvectores de toda diagonal.",
            "det(D) = a*d     D^-1 = diag(1/a, 1/d)  si a,d != 0.",
        ],
        "props": ["det = a*d", "Inversa: diag(1/a,1/d)", "Ejes = eigenvectores"],
        "hint": "A/D ajustan eje X.  W/S ajustan eje Y. Encaja la figura.",
    },
}

# ─────────────────────────────────────────────────────────
#  Fuentes
# ─────────────────────────────────────────────────────────
def make_font(size, bold=False):
    try:
        return pygame.font.SysFont(None, size, bold=bold)
    except Exception:
        return pygame.font.Font(None, size)

F = {
    "title":  make_font(52, True),
    "title2": make_font(38, True),
    "sub":    make_font(26, True),
    "body":   make_font(19),
    "small":  make_font(15),
    "btn":    make_font(19, True),
    "mono":   make_font(17),
}


#  Helpers de dibujo

def txt(surface, text, x, y, fk="body", color=WHITE, center=False):
    try:
        img = F[fk].render(str(text), True, color)
        r = img.get_rect()
        if center:
            r.center = (x, y)
        else:
            r.topleft = (x, y)
        surface.blit(img, r)
        return r
    except Exception:
        return pygame.Rect(x, y, 0, 0)

def box(surface, rect, bg, border=None, bw=2, radius=8):
    pygame.draw.rect(surface, bg, rect, border_radius=radius)
    if border:
        pygame.draw.rect(surface, border, rect, bw, border_radius=radius)

def arr(surface, x1, y1, x2, y2, color, w=2):
    dx = x2 - x1; dy = y2 - y1
    if math.hypot(dx, dy) < 4:
        return
    pygame.draw.line(surface, color, (x1, y1), (x2, y2), w)
    a = math.atan2(dy, dx)
    for da in (2.5, -2.5):
        ex = x2 - 11 * math.cos(a + da)
        ey = y2 - 11 * math.sin(a + da)
        pygame.draw.line(surface, color, (x2, y2), (int(ex), int(ey)), w)


#  Rejilla transformada

class Grid:
    def __init__(self, cx, cy, unit=52, rng=4):
        self.cx = cx; self.cy = cy; self.u = unit; self.r = rng

    def sc(self, x, y):
        return (int(self.cx + x * self.u), int(self.cy - y * self.u))

    def draw(self, surface, M):
        r = self.r
        for i in range(-r, r + 1):
            pygame.draw.line(surface, (52, 52, 72), self.sc(-r, i), self.sc(r, i), 1)
            pygame.draw.line(surface, (52, 52, 72), self.sc(i, -r), self.sc(i, r), 1)
        def tv(x, y):
            return self.sc(M[0,0]*x+M[0,1]*y, M[1,0]*x+M[1,1]*y)
        for i in range(-r, r + 1):
            pygame.draw.line(surface, (29, 118, 88), tv(-r,i), tv(r,i), 1)
            pygame.draw.line(surface, (29, 118, 88), tv(i,-r), tv(i,r), 1)
        pygame.draw.line(surface, (75, 75, 95), self.sc(-r,0), self.sc(r,0), 1)
        pygame.draw.line(surface, (75, 75, 95), self.sc(0,-r), self.sc(0,r), 1)
        o = self.sc(0, 0)
        e1 = (M[0,0], M[1,0]); e2 = (M[0,1], M[1,1])
        arr(surface, o[0], o[1], *self.sc(*e1), BLUE, 3)
        arr(surface, o[0], o[1], *self.sc(*e2), AMBER, 3)
        pts = [tv(x,y) for x,y in [(0,0),(1,0),(1,1),(0,1)]]
        pygame.draw.polygon(surface, TEAL, pts, 2)
        s1 = self.sc(e1[0]+0.15, e1[1]+0.15)
        s2 = self.sc(e2[0]+0.15, e2[1]+0.15)
        txt(surface, "e1", s1[0], s1[1], "small", BLUE)
        txt(surface, "e2", s2[0], s2[1], "small", AMBER)


#  HUD comun para juegos

def hud(surface, name, score, lives, color, hint, msg="", mc=WHITE):
    box(surface, (0, 0, W, 52), PANEL, radius=0)
    txt(surface, NOMBRES[name], 16, 16, "btn", color)
    txt(surface, hint, W//2, 16, "small", GRAY, center=True)
    txt(surface, f"Pts: {score}", W - 150, 16, "btn", WHITE)
    for i in range(max(0, lives)):
        pygame.draw.circle(surface, color, (W - 270 + i * 22, 27), 7)
    txt(surface, "ESC = volver", 16, H - 22, "small", GRAY)
    if msg:
        txt(surface, msg, W//2, H//2 - 55, "sub", mc, center=True)


#  PANTALLA: Menu

class Menu:
    def __init__(self):
        self.hov = -1
        bw, bh, gap = 224, 70, 14
        cols = 4
        ox = (W - (cols * bw + (cols-1)*gap)) // 2
        oy = 300
        self.btns = []
        for i, name in enumerate(MATRIX_TYPES):
            c = i % cols; r = i // cols
            rx = ox + c*(bw+gap); ry = oy + r*(bh+gap)
            self.btns.append((pygame.Rect(rx, ry, bw, bh), name))

    def handle(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.hov = -1
            for i, (r, _) in enumerate(self.btns):
                if r.collidepoint(event.pos):
                    self.hov = i
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for _, (r, name) in enumerate(self.btns):
                if r.collidepoint(event.pos):
                    return name
        return None

    def draw(self, surface):
        surface.fill(BG)
        txt(surface, "MATRICES EN ACCION", W//2, 72, "title", WHITE, center=True)
        txt(surface, "Educacion Visual Interactiva con Pygame",
            W//2, 130, "sub", GRAY, center=True)
        pygame.draw.line(surface, TEAL, (W//2-220, 168), (W//2+220, 168), 1)
        txt(surface, "Elige un tipo de matriz para estudiar y jugar:",
            W//2, 200, "body", LIGHT, center=True)
        txt(surface, "Controles: flechas  |  ESPACIO  |  ESC para volver",
            W//2, 235, "small", GRAY, center=True)
        for i, (r, name) in enumerate(self.btns):
            col = INFO[name]["color"]
            hov = (i == self.hov)
            bg  = col if hov else CARD
            box(surface, r, bg, col, bw=2, radius=12)
            txt(surface, NOMBRES[name], r.centerx, r.centery,
                "btn", WHITE if hov else LIGHT, center=True)
        txt(surface, "ESC para salir", W//2, H - 26, "small", GRAY, center=True)


#  PANTALLA: Explicacion

class Explain:
    def __init__(self, name):
        self.name  = name
        self.info  = INFO[name]
        self.color = self.info["color"]
        self.grid  = Grid(cx=W*3//4, cy=H//2 - 10)
        self._t    = 0
        self.b_game = pygame.Rect(250, H - 88, 265, 48)
        self.b_back = pygame.Rect(30,  H - 88, 200, 48)

    def _M(self):
        t = self._t; n = self.name
        if n == "Identidad":
            return np.eye(2)
        elif n == "Escalar":
            k = 1 + 0.8*math.sin(t*0.025)
            return np.array([[k,0],[0,k]])
        elif n == "Rotacion":
            a = t*0.018
            return np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])
        elif n == "Reflexion":
            p = (math.sin(t*0.015)+1)*0.5
            return np.array([[1,0],[0,-1+2*(1-p)]])
        elif n == "Proyeccion":
            return np.array([[1,0],[0,0]])
        elif n == "Cizallamiento":
            k = 1.2*math.sin(t*0.02)
            return np.array([[1,k],[0,1]])
        elif n == "Diagonal":
            a = 1+0.8*math.sin(t*0.02); d = 1+0.8*math.cos(t*0.025)
            return np.array([[a,0],[0,d]])
        return np.eye(2)

    def handle(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                return "game"
            if event.key == pygame.K_ESCAPE:
                return "menu"
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.b_game.collidepoint(event.pos): return "game"
            if self.b_back.collidepoint(event.pos): return "menu"
        return None

    def draw(self, surface):
        self._t += 1
        surface.fill(BG)
        col = self.color

        # Panel izquierdo
        box(surface, (10, 10, 545, H-20), PANEL, radius=14)
        txt(surface, "Matriz de " + self.name, 30, 36, "title2", col)
        txt(surface, self.info["formula"], 30, 84, "mono", LIGHT)
        for i, row in enumerate(self.info["mat"]):
            txt(surface, row, 30, 120+i*28, "mono", col)
        pygame.draw.line(surface, col, (20, 190), (530, 190), 1)
        for i, line in enumerate(self.info["desc"]):
            txt(surface, line, 26, 206+i*30, "body", LIGHT)
        # Propiedades
        box(surface, (20, 372, 510, 88), CARD, radius=10)
        txt(surface, "Propiedades clave:", 34, 384, "small", col)
        for i, p in enumerate(self.info["props"]):
            txt(surface, "  " + p, 34, 404+i*22, "small", LIGHT)
        # Hint juego
        box(surface, (20, 476, 510, 52), CARD, radius=10)
        txt(surface, "JUEGO: " + self.info["hint"], 30, 489, "small", GRAY)
        txt(surface, "ENTER o ESPACIO = Jugar", 30, 509, "small", col)
        # Botones
        box(surface, self.b_back, CARD, GRAY, bw=1, radius=10)
        txt(surface, "< Volver al menu",
            self.b_back.centerx, self.b_back.centery, "btn", LIGHT, center=True)
        box(surface, self.b_game, col, col, bw=2, radius=10)
        txt(surface, "Jugar minijuego  >",
            self.b_game.centerx, self.b_game.centery, "btn", WHITE, center=True)

        # Panel derecho
        box(surface, (570, 10, W-580, H-20), PANEL, radius=14)
        txt(surface, "Transformacion en tiempo real",
            W*3//4, 34, "small", GRAY, center=True)
        M = self._M()
        self.grid.draw(surface, M)
        txt(surface, "e1=azul  e2=naranja",
            W*3//4, H-40, "small", GRAY, center=True)
        d = float(np.linalg.det(M))
        txt(surface, f"det(A) = {d:.3f}", W*3//4, H-24, "small", col, center=True)
        txt(surface, "ESC = menu", W-80, H-20, "small", GRAY)


#  JUEGO 1 — Identidad

class G1:
    name = "Identidad"
    def __init__(self):
        self.score=0; self.lives=3; self.won=False
        self.msg=""; self.mc=WHITE; self.mt=0
        self.px=W//2; self.py=H//2
        self.coins=[(random.randint(80,W-80), random.randint(70,H-65)) for _ in range(10)]
        self.walls=[pygame.Rect(random.randint(80,W-180), random.randint(70,H-100), 65,20)
                    for _ in range(7)]
        self.color=INFO[self.name]["color"]

    def handle(self, e):
        if e.type==pygame.KEYDOWN and e.key==pygame.K_ESCAPE: return "explain"
        return None

    def update(self):
        k=pygame.key.get_pressed()
        dx=(k[pygame.K_RIGHT] or k[pygame.K_d]) - (k[pygame.K_LEFT] or k[pygame.K_a])
        dy=(k[pygame.K_DOWN]  or k[pygame.K_s]) - (k[pygame.K_UP]   or k[pygame.K_w])
        nx=max(20,min(W-20,self.px+dx*4))
        ny=max(55,min(H-20,self.py+dy*4))
        pr=pygame.Rect(nx-12,ny-12,24,24)
        if not any(pr.colliderect(w) for w in self.walls):
            self.px,self.py=nx,ny
        self.coins=[c for c in self.coins if math.dist((self.px,self.py),c)>22]
        self.score=(10-len(self.coins))*100
        if not self.coins: self.won=True
        if self.mt>0: self.mt-=1

    def draw(self, surface):
        surface.fill(BG)
        for w in self.walls: box(surface,w,CORAL,radius=4)
        for cx,cy in self.coins:
            pygame.draw.circle(surface,AMBER,(cx,cy),11)
            pygame.draw.circle(surface,WHITE,(cx,cy),11,2)
        pygame.draw.circle(surface,TEAL,(int(self.px),int(self.py)),15)
        pygame.draw.circle(surface,WHITE,(int(self.px),int(self.py)),15,2)
        hud(surface,self.name,self.score,self.lives,self.color,
            INFO[self.name]["hint"],self.msg if self.mt>0 else "",self.mc)
        txt(surface,"I*v=v (sin deformacion)  |  WASD o flechas para mover",
            W//2,H-38,"small",TEAL,center=True)
        txt(surface,f"Monedas restantes: {len(self.coins)}",W//2,58,"body",WHITE,center=True)


#  JUEGO 2 — Escalar

class G2:
    name = "Escalar"
    def __init__(self):
        self.score=0; self.lives=3; self.won=False
        self.msg=""; self.mc=WHITE; self.mt=0
        self.k=1.0; self.bx=100.0
        self.walls=self._nw(); self.passed=0
        self.color=INFO[self.name]["color"]

    def _nw(self):
        return [{"x":350+i*130,"gy":random.randint(160,H-160),
                 "gh":random.randint(55,100)} for i in range(5)]

    def handle(self, e):
        if e.type==pygame.KEYDOWN and e.key==pygame.K_ESCAPE: return "explain"
        return None

    def update(self):
        k=pygame.key.get_pressed()
        if k[pygame.K_UP]:   self.k=min(3.2,self.k+0.025)
        if k[pygame.K_DOWN]: self.k=max(0.2,self.k-0.025)
        self.bx+=1.8
        r=int(18*self.k); py=H//2
        for w in self.walls:
            if abs(self.bx-w["x"])<10:
                if py-r<w["gy"]-w["gh"]//2 or py+r>w["gy"]+w["gh"]//2:
                    self.lives-=1
                    self.msg="Choque! Ajusta k."; self.mc=RED; self.mt=90
                    self.bx=100.0; self.walls=self._nw(); return
                else:
                    self.passed+=1; self.score+=200
                    self.msg=f"Pasaste! k={self.k:.2f}"; self.mc=TEAL; self.mt=70
        if self.bx>W+80: self.bx=100.0; self.walls=self._nw()
        if self.passed>=5: self.won=True
        if self.mt>0: self.mt-=1

    def draw(self, surface):
        surface.fill(BG)
        for w in self.walls:
            th=w["gy"]-w["gh"]//2-52
            if th>0: box(surface,(w["x"]-14,52,28,th),CORAL,radius=5)
            by=w["gy"]+w["gh"]//2; bh=H-by
            if bh>0: box(surface,(w["x"]-14,by,28,bh),CORAL,radius=5)
        r=int(18*self.k)
        pygame.draw.circle(surface,AMBER,(int(self.bx),H//2),r)
        pygame.draw.circle(surface,WHITE,(int(self.bx),H//2),r,2)
        hud(surface,self.name,self.score,self.lives,self.color,
            INFO[self.name]["hint"],self.msg if self.mt>0 else "",self.mc)
        txt(surface,f"k={self.k:.2f}  radio={r}px  Pasadas: {self.passed}/5",
            W//2,H-38,"small",AMBER,center=True)
        txt(surface,"Flecha Arriba = agranda   |   Flecha Abajo = encoge",
            W//2,58,"body",WHITE,center=True)


#  JUEGO 3 — Rotacion

class G3:
    name = "Rotacion"
    def __init__(self):
        self.score=0; self.lives=3; self.won=False
        self.msg=""; self.mc=WHITE; self.mt=0
        self.angle=0.0; self.px=W//2; self.py=H//2
        self.bullets=[]; self.targets=self._sp(); self.cd=0
        self.color=INFO[self.name]["color"]

    def _sp(self):
        return [{"x":random.randint(80,W-80),"y":random.randint(80,H-80)} for _ in range(5)]

    def handle(self, e):
        if e.type==pygame.KEYDOWN:
            if e.key==pygame.K_ESCAPE: return "explain"
            if e.key==pygame.K_SPACE and self.cd<=0:
                self.bullets.append({
                    "x":self.px,"y":self.py,
                    "dx":math.cos(self.angle)*7,"dy":math.sin(self.angle)*7})
                self.cd=16
        return None

    def update(self):
        k=pygame.key.get_pressed()
        if k[pygame.K_LEFT]  or k[pygame.K_a]: self.angle-=0.045
        if k[pygame.K_RIGHT] or k[pygame.K_d]: self.angle+=0.045
        self.cd-=1
        for b in self.bullets: b["x"]+=b["dx"]; b["y"]+=b["dy"]
        self.bullets=[b for b in self.bullets if 0<b["x"]<W and 0<b["y"]<H]
        for t in list(self.targets):
            for b in list(self.bullets):
                if math.dist((b["x"],b["y"]),(t["x"],t["y"]))<24:
                    self.targets.remove(t)
                    if b in self.bullets: self.bullets.remove(b)
                    self.score+=300
                    self.msg="Impacto! R(t) apunta bien."; self.mc=BLUE; self.mt=60
                    break
        if not self.targets: self.score+=500; self.targets=self._sp(); self.won=True
        if self.mt>0: self.mt-=1

    def draw(self, surface):
        surface.fill(BG)
        for t in self.targets:
            pygame.draw.circle(surface,CORAL,(t["x"],t["y"]),20)
            pygame.draw.circle(surface,WHITE,(t["x"],t["y"]),20,2)
            pygame.draw.line(surface,WHITE,(t["x"]-20,t["y"]),(t["x"]+20,t["y"]),1)
            pygame.draw.line(surface,WHITE,(t["x"],t["y"]-20),(t["x"],t["y"]+20),1)
        for b in self.bullets:
            pygame.draw.circle(surface,AMBER,(int(b["x"]),int(b["y"])),5)
        a=self.angle
        tip=(self.px+math.cos(a)*22,self.py+math.sin(a)*22)
        lf=(self.px+math.cos(a+2.4)*14,self.py+math.sin(a+2.4)*14)
        rt=(self.px+math.cos(a-2.4)*14,self.py+math.sin(a-2.4)*14)
        pygame.draw.polygon(surface,BLUE,[tip,lf,rt])
        pygame.draw.polygon(surface,WHITE,[tip,lf,rt],2)
        arr(surface,int(self.px),int(self.py),
            int(self.px+math.cos(a)*48),int(self.py+math.sin(a)*48),BLUE,1)
        hud(surface,self.name,self.score,self.lives,self.color,
            INFO[self.name]["hint"],self.msg if self.mt>0 else "",self.mc)
        deg=math.degrees(self.angle)%360
        txt(surface,f"theta={deg:.1f}  e1=({math.cos(a):.2f},{math.sin(a):.2f})",
            W//2,H-38,"small",BLUE,center=True)
        txt(surface,"Flechas izq/der = rotar  |  ESPACIO = disparar",
            W//2,58,"body",WHITE,center=True)


#  JUEGO 4 — Reflexion

class G4:
    name = "Reflexion"
    def __init__(self):
        self.score=0; self.lives=3; self.won=False
        self.msg=""; self.mc=WHITE; self.mt=0
        self.sx=float(W//2); self.sy=float(H//2)
        self.axis="X"; self.target=self._nt(); self.rounds=0
        self.color=INFO[self.name]["color"]

    def _nt(self):
        self.axis=random.choice(["X","Y","XY"])
        return (random.randint(120,W-120),random.randint(80,H-80))

    def handle(self, e):
        if e.type==pygame.KEYDOWN:
            if e.key==pygame.K_ESCAPE: return "explain"
            if e.key==pygame.K_SPACE:
                cx=W//2; cy=H//2
                vx=self.sx-cx; vy=self.sy-cy
                if self.axis in ("Y","XY"): vx=-vx
                if self.axis in ("X","XY"): vy=-vy
                self.sx=cx+vx; self.sy=cy+vy
        return None

    def update(self):
        k=pygame.key.get_pressed(); sp=3
        if k[pygame.K_LEFT]:  self.sx-=sp
        if k[pygame.K_RIGHT]: self.sx+=sp
        if k[pygame.K_UP]:    self.sy-=sp
        if k[pygame.K_DOWN]:  self.sy+=sp
        self.sx=max(20,min(W-20,self.sx)); self.sy=max(55,min(H-20,self.sy))
        tx,ty=self.target
        if math.dist((self.sx,self.sy),(tx,ty))<28:
            self.rounds+=1; self.score+=400
            self.msg=f"Encajado! Eje {self.axis}"; self.mc=PINK; self.mt=80
            self.target=self._nt(); self.sx=W//2; self.sy=H//2
        if self.rounds>=5: self.won=True
        if self.mt>0: self.mt-=1

    def draw(self, surface):
        surface.fill(BG)
        cx=W//2; cy=H//2
        pygame.draw.line(surface,(52,52,70),(cx,55),(cx,H),1)
        pygame.draw.line(surface,(52,52,70),(0,cy),(W,cy),1)
        tx,ty=self.target
        box(surface,pygame.Rect(tx-24,ty-24,48,48),CARD,PINK,bw=2,radius=6)
        txt(surface,"*",tx,ty,"sub",PINK,center=True)
        sx,sy=int(self.sx),int(self.sy)
        box(surface,pygame.Rect(sx-20,sy-20,40,40),TEAL,WHITE,bw=2,radius=6)
        vx=sx-cx; vy=sy-cy
        gvx=-vx if self.axis in ("Y","XY") else vx
        gvy=-vy if self.axis in ("X","XY") else vy
        gx=cx+gvx; gy=cy+gvy
        box(surface,pygame.Rect(gx-20,gy-20,40,40),CARD,PINK,bw=1,radius=6)
        hud(surface,self.name,self.score,self.lives,self.color,
            INFO[self.name]["hint"],self.msg if self.mt>0 else "",self.mc)
        txt(surface,f"Eje actual: {self.axis}   Completadas: {self.rounds}/5",
            W//2,H-38,"small",PINK,center=True)
        txt(surface,"Flechas = mover  |  ESPACIO = reflejar",
            W//2,58,"body",WHITE,center=True)


#  JUEGO 5 — Proyeccion

class G5:
    name = "Proyeccion"
    def __init__(self):
        self.score=0; self.lives=3; self.won=False
        self.msg=""; self.mc=WHITE; self.mt=0
        self.ox=W//2; self.oy=200
        self.zones=self._nz(); self.caught=0; self.hold=0
        self.color=INFO[self.name]["color"]

    def _nz(self):
        return [{"x":random.randint(100,W-100),"w":random.randint(45,85)} for _ in range(4)]

    def handle(self, e):
        if e.type==pygame.KEYDOWN and e.key==pygame.K_ESCAPE: return "explain"
        return None

    def update(self):
        k=pygame.key.get_pressed()
        if k[pygame.K_LEFT]:  self.ox-=4
        if k[pygame.K_RIGHT]: self.ox+=4
        self.ox=max(40,min(W-40,self.ox))
        on=any(abs(self.ox-z["x"])<z["w"]//2 for z in self.zones)
        if on:
            self.hold+=1
            if self.hold>=60:
                self.caught+=1; self.score+=400; self.hold=0
                self.msg="Zona alcanzada!"; self.mc=CORAL; self.mt=70
                self.zones=self._nz()
        else:
            self.hold=0
        if self.caught>=5: self.won=True
        if self.mt>0: self.mt-=1

    def draw(self, surface):
        surface.fill(BG)
        gnd=H-90
        pygame.draw.line(surface,(70,70,90),(0,gnd),(W,gnd),2)
        for z in self.zones:
            box(surface,(z["x"]-z["w"]//2,gnd-8,z["w"],16),CORAL,radius=4)
        pygame.draw.circle(surface,BLUE,(self.ox,self.oy),28)
        pygame.draw.circle(surface,WHITE,(self.ox,self.oy),28,2)
        pygame.draw.line(surface,(70,70,90),(self.ox,self.oy+30),(self.ox,gnd-5),1)
        pygame.draw.ellipse(surface,CORAL,pygame.Rect(self.ox-22,gnd-9,44,17))
        if self.hold>0:
            pct=self.hold/60
            box(surface,(self.ox-30,self.oy-52,int(60*pct),7),TEAL,radius=3)
        hud(surface,self.name,self.score,self.lives,self.color,
            INFO[self.name]["hint"],self.msg if self.mt>0 else "",self.mc)
        txt(surface,f"P*({self.ox},{self.oy}) = ({self.ox},0)   Zonas: {self.caught}/5",
            W//2,H-38,"small",CORAL,center=True)
        txt(surface,"Flechas izq/der para mover. Mantén sombra en zona naranja.",
            W//2,58,"body",WHITE,center=True)

#  JUEGO 6 — Cizallamiento

class G6:
    name = "Cizallamiento"
    def __init__(self):
        self.score=0; self.lives=3; self.won=False
        self.msg=""; self.mc=WHITE; self.mt=0
        self.k=0.0; self.px=W//2; self.py=H//2
        self.darts=[]; self.dt=0; self.ticks=0
        self.color=INFO[self.name]["color"]

    def _pts(self):
        return [(int(self.px+bx+self.k*by),int(self.py+by))
                for bx,by in [(-26,-36),(26,-36),(26,36),(-26,36)]]

    def _hit(self, px, py, poly):
        inside=False; j=len(poly)-1
        for i in range(len(poly)):
            xi,yi=poly[i]; xj,yj=poly[j]
            if((yi>py)!=(yj>py)) and (px<(xj-xi)*(py-yi)/(yj-yi+1e-9)+xi):
                inside=not inside
            j=i
        return inside

    def handle(self, e):
        if e.type==pygame.KEYDOWN and e.key==pygame.K_ESCAPE: return "explain"
        return None

    def update(self):
        self.ticks+=1
        k=pygame.key.get_pressed()
        if k[pygame.K_UP]:   self.k=min(2.0,self.k+0.04)
        if k[pygame.K_DOWN]: self.k=max(-2.0,self.k-0.04)
        if k[pygame.K_LEFT]:  self.px=max(50,self.px-3)
        if k[pygame.K_RIGHT]: self.px=min(W-50,self.px+3)
        self.dt-=1
        if self.dt<=0:
            self.darts.append({"x":random.randint(50,W-50),"y":52,
                               "s":random.uniform(3,6),"w":random.randint(8,20)})
            self.dt=max(18,55-self.ticks//80)
        for d in self.darts: d["y"]+=d["s"]
        self.darts=[d for d in self.darts if d["y"]<H+20]
        pts=self._pts()
        for d in list(self.darts):
            if self._hit(d["x"],d["y"],pts):
                self.lives-=1
                self.msg="Golpe! Ajusta k."; self.mc=RED; self.mt=80
                self.darts=[]; break
        self.score=self.ticks*2
        if self.ticks>=1800: self.won=True
        if self.mt>0: self.mt-=1
        if self.lives<0: self.lives=0

    def draw(self, surface):
        surface.fill(BG)
        for d in self.darts:
            box(surface,(int(d["x"]-d["w"]//2),int(d["y"])-5,int(d["w"]),26),CORAL,radius=3)
        pts=self._pts()
        pygame.draw.polygon(surface,PURPLE,pts)
        pygame.draw.polygon(surface,WHITE,pts,2)
        hud(surface,self.name,self.score,self.lives,self.color,
            INFO[self.name]["hint"],self.msg if self.mt>0 else "",self.mc)
        txt(surface,f"k={self.k:.2f}  (x,y)->(x+{self.k:.2f}*y, y)  Tiempo: {self.ticks//60}s/30s",
            W//2,H-38,"small",PURPLE,center=True)
        txt(surface,"Flechas Arriba/Abajo ajustan k  |  izq/der para mover",
            W//2,58,"body",WHITE,center=True)
        if self.lives<=0:
            txt(surface,"Sin vidas. Pulsa ESC para volver.",
                W//2,H//2,"sub",RED,center=True)

#  JUEGO 7 — Diagonal

class G7:
    name = "Diagonal"
    def __init__(self):
        self.score=0; self.lives=3; self.won=False
        self.msg=""; self.mc=WHITE; self.mt=0
        self.da=1.0; self.dd=1.0
        self.frame=self._nf(); self.matched=0
        self.color=INFO[self.name]["color"]

    def _nf(self):
        return (round(random.uniform(0.4,2.6),1),round(random.uniform(0.4,2.6),1))

    def handle(self, e):
        if e.type==pygame.KEYDOWN and e.key==pygame.K_ESCAPE: return "explain"
        return None

    def update(self):
        k=pygame.key.get_pressed(); sp=0.022
        if k[pygame.K_d]: self.da=min(3.0,self.da+sp)
        if k[pygame.K_a]: self.da=max(0.1,self.da-sp)
        if k[pygame.K_w]: self.dd=min(3.0,self.dd+sp)
        if k[pygame.K_s]: self.dd=max(0.1,self.dd-sp)
        fa,fd=self.frame
        if abs(self.da-fa)<0.12 and abs(self.dd-fd)<0.12:
            self.matched+=1; self.score+=500
            self.msg=f"Match! diag({self.da:.1f},{self.dd:.1f})"; self.mc=GREEN; self.mt=90
            self.frame=self._nf()
            if self.matched>=5: self.won=True
        if self.mt>0: self.mt-=1

    def draw(self, surface):
        surface.fill(BG)
        cx=W//2; cy=H//2
        fa,fd=self.frame
        tw=int(55*fa); th=int(55*fd)
        pw=int(55*self.da); ph=int(55*self.dd)
        box(surface,pygame.Rect(cx-tw,cy-th,2*tw,2*th),CARD,GREEN,bw=2,radius=8)
        txt(surface,f"objetivo: a={fa:.1f}  d={fd:.1f}",cx,cy-th-18,"small",GREEN,center=True)
        box(surface,pygame.Rect(cx-pw,cy-ph,2*pw,2*ph),AMBER,WHITE,bw=2,radius=8)
        arr(surface,cx,cy,cx+int(70*self.da),cy,BLUE,2)
        arr(surface,cx,cy,cx,cy-int(70*self.dd),CORAL,2)
        txt(surface,f"a={self.da:.1f}",cx+int(70*self.da)+5,cy-8,"small",BLUE)
        txt(surface,f"d={self.dd:.1f}",cx+5,cy-int(70*self.dd)-10,"small",CORAL)
        hud(surface,self.name,self.score,self.lives,self.color,
            INFO[self.name]["hint"],self.msg if self.mt>0 else "",self.mc)
        txt(surface,f"D=diag({self.da:.1f},{self.dd:.1f})  A/D = eje X  |  W/S = eje Y",
            W//2,H-38,"small",AMBER,center=True)
        txt(surface,f"Completadas: {self.matched}/5",W//2,58,"body",WHITE,center=True)


#  Mapa de juegos

GAMES = {
    "Identidad":     G1,
    "Escalar":       G2,
    "Rotacion":      G3,
    "Reflexion":     G4,
    "Proyeccion":    G5,
    "Cizallamiento": G6,
    "Diagonal":      G7,
}

#  Loop principal

def main():
    clock   = pygame.time.Clock()
    state   = "menu"
    current = None
    screen  = Menu()

    # Overlay pre-creado UNA sola vez (evita crash en Windows con SRCALPHA en loop)
    overlay = pygame.Surface((W, H))
    overlay.set_alpha(150)
    overlay.fill((0, 0, 0))

    # Forzar primer render antes de entrar al loop
    surf.fill(BG)
    txt(surf, "Cargando...", W//2, H//2, "sub", TEAL, center=True)
    pygame.display.flip()
    pygame.event.pump()   # vaciar cola de eventos inicial en Windows

    running = True
    while running:
        try:
            # ── Eventos ──────────────────────────────────────
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    break

                result = None
                try:
                    result = screen.handle(event)
                except Exception:
                    traceback.print_exc()

                if result is None:
                    continue

                if state == "menu":
                    current = result
                    state   = "explain"
                    screen  = Explain(current)

                elif state == "explain":
                    if result == "menu":
                        state  = "menu"
                        screen = Menu()
                    elif result == "game":
                        state  = "game"
                        screen = GAMES[current]()

                elif state == "game":
                    if result == "explain":
                        state  = "explain"
                        screen = Explain(current)
                    elif result == "menu":
                        state  = "menu"
                        screen = Menu()

            if not running:
                break

            # ── Update ───────────────────────────────────────
            try:
                if hasattr(screen, "update"):
                    screen.update()
            except Exception:
                traceback.print_exc()

            # ── Draw ─────────────────────────────────────────
            try:
                screen.draw(surf)
            except Exception:
                traceback.print_exc()
                surf.fill(BG)
                txt(surf, "Error de dibujo — revisa la consola", W//2, H//2,
                    "sub", RED, center=True)

            # ── Pantalla de victoria ─────────────────────────
            if state == "game" and getattr(screen, "won", False):
                surf.blit(overlay, (0, 0))
                col = INFO[current]["color"]
                txt(surf, "COMPLETADO!", W//2, H//2-60, "title2", col, center=True)
                txt(surf, f"Puntuacion: {screen.score}",
                    W//2, H//2, "sub", WHITE, center=True)
                txt(surf, "ENTER = ver explicacion   |   ESC = menu",
                    W//2, H//2+56, "body", LIGHT, center=True)
                keys = pygame.key.get_pressed()
                if keys[pygame.K_RETURN]:
                    state  = "explain"
                    screen = Explain(current)
                elif keys[pygame.K_ESCAPE]:
                    state  = "menu"
                    screen = Menu()

            pygame.display.flip()
            clock.tick(FPS)

        except Exception:
            print("\n" + "="*55)
            print("ERROR inesperado — copia este texto:")
            traceback.print_exc()
            print("="*55 + "\n")
            # No cerrar — intentar continuar en el siguiente frame
            pygame.event.pump()
            clock.tick(FPS)

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        print("\nERROR FATAL al iniciar:")
        traceback.print_exc()
        input("Presiona ENTER para cerrar...")
        try:
            pygame.quit()
        except Exception:
            pass
        sys.exit(100)
