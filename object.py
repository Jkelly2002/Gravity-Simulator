import math
import cv2
import matplotlib.pyplot as plt
import pygame
import variables
class object:
    
    def __init__(self,name, x,y,dx,dy,mass, size, color=(250,250,250), center = False):
        self.name = name
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.mass = mass
        self.size = size
        self.color = color
        self.vectors = []
        self.center = center
        self.xpath = []
        self.ypath = []
    def get_vectors(self, bodies):
        vectors = []
        for i in bodies:
            smass = self.mass
            if i != self:
               angle = math.atan2((i.y - self.y), (i.x - self.x))
               dist = math.pow((math.pow(self.y-i.y,2)+ math.pow(self.x - i.x,2)), .5)
               
               #print(self.name)
               
               #print(math.degrees(angle))
               #print(dist)
               try:
                   gravity = ((i.mass * self.mass)/math.pow((dist),2)) * 10000000
               except:
                    gravity = 0
               vec = [gravity, angle]
               vectors.append(vec)
        self.vectors = vectors
                
    def vector(self, time):
        if self.center==False:
            for i in self.vectors:
                self.dx = self.dx + (i[0]/self.mass) * math.cos(i[1]) * time/variables.time
                self.dy = self.dy + (i[0]/self.mass) * math.sin(i[1]) * time/variables.time
    def velocity(self, time):
        if self.center == False:
            self.x = self.x + self.dx * time/variables.time
            self.y = self.y + self.dy * time/variables.time
            self.xpath.append(self.x)
            self.ypath.append(self.y)
        
    def render(self, centerx, centery, zoom=10, middle=(450,450)):
        xdist = self.x - centerx
        ydist = self.y - centery
        x = xdist + int(middle[0]*zoom)
        y = ydist + int(middle[1]*zoom)
        #print(centerx)
        pygame.draw.circle(variables.screen, self.color, (int(x/ zoom), int(y/zoom)), max(int(self.size/zoom),1))
    
    def drawPath(self, centerx, centery, zoom, middle):
        # Keep last 100 positions
        if len(self.xpath) > 100:
            self.xpath = self.xpath[-100:]
            self.ypath = self.ypath[-100:]

        trail_length = len(self.xpath)
        for i in range(trail_length):
            xdist = self.xpath[i] - centerx
            ydist = self.ypath[i] - centery
            x = xdist + int(middle[0] * zoom)
            y = ydist + int(middle[1] * zoom)

            
            fade = int(255 * (i / trail_length)) 
            color = (fade, fade, 255) 

      
            trail_surface = pygame.Surface((2, 2), pygame.SRCALPHA)
            pygame.draw.circle(trail_surface, (color[0], color[1], color[2], 180), (1, 1), 1)
            variables.screen.blit(trail_surface, (x / zoom, y / zoom))
            
        
            
    def collision(self, bodies):
        collisions = []
        for i in bodies:
            dist = math.pow(math.pow(i.x - self.x,2) + math.pow(i.y - self.y,2),.5) - (self.size + i.size)
            
            if math.fabs(dist) < self.size/10:
                #print((dist))
                #print((self.size + i.size))
                if not(i.center):
                    #break
                    collisions.append(i)
        for i in collisions:
            
            if i.mass > self.mass:
                i.dx = ((i.dx*i.mass) +(self.dx*self.mass)) / (self.mass + i.mass)
                i.dy = ((i.dy*i.mass) + (self.dy*self.mass)) / (self.mass + i.mass)
                i.mass = self.mass + i.mass
                i.size = math.pow(math.pow(i.size,2) + math.pow(self.size,2), .5)
                bodies.remove(self)
                break
            else:
                self.dx = ((i.dx*i.mass)+(self.dx*self.mass)) /  (self.mass + i.mass)
                self.dy = ((i.dy*i.mass)+(self.dy*self.mass)) / (self.mass + i.mass)
                self.mass = self.mass + i.mass
                self.size = math.pow(math.pow(i.size,2) + math.pow(self.size,2), .5)
                
                bodies.remove(i)
        return bodies
        