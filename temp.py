import fitz,random

d=fitz.open()
p=d.new_page(width=400,height=400)
p.draw_rec(p.rect,color=None, fill=(.01,.01,.08))

for _ in range(60):
    x,y=random.randint(5,395),random.randint(5,395)
    p.draw_circle((x,y),2,color=None,fill=(1,.7,.2))
    
for r,c in [(100,(.3,.1,.8)),(75,(1,.3,.2)),(48,(1,.7,.1)),(30,(0,0,0))]:
    p.draw_circle((200,190),r,color=None,fill=c)
    
p.insert_text((115,340),"BLACK HOLE", fontsize=25,color=(1,.8,.3))

d.save("Black_Hole.pdf")
d.close()