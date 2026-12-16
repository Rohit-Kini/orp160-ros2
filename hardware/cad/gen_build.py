import json, math
from pathlib import Path

OUT = Path(__file__).resolve().parent / "orp_chassis_build.json"

C=[]
def c(cmd, **p): C.append({"command":cmd,"params":p})
for n,e in [("D","160 mm"),("T","2.5 mm"),("P","20 mm"),("hole_d","3.5 mm"),("H1","60 mm"),("H2","60 mm"),
            ("post","10 mm"),("wheel_d","65 mm"),("wheel_w","12 mm"),("wheel_x","57 mm"),("gap","2 mm"),
            ("mot_t","18.8 mm"),("mot_l","70 mm"),("mot_h","22.5 mm"),("shaft_off","11.3 mm")]:
    c("parameters.add", name=n, expression=e)
grid=[(i,j) for i in range(-4,5) for j in range(-4,5) if i*i+j*j<=13]
assert len(grid)==45
plates=[("Plate_Bottom","0"),("Plate_Mid","T + H1"),("Plate_Top","2*T + H1 + H2")]
for name,z in plates:
    c("solid.cylinder", diameter="D", height="T", base=[0,0,z], operation="new", body_name=name, name=name)
    c("sketch.create", plane="XY", offset=z, name=name+"_GridSk")
    for i,j in grid:
        c("sketch.circle.center", center=[f"{i}*P", f"{j}*P"], diameter="hole_d")
    c("sketch.finish")
    c("solid.extrude", distance="T", operation="cut", name=name+"_Grid")
# wheel slots
for s in (1,-1):
    c("solid.box", length="wheel_w + 2*gap", width="wheel_d + 2*gap + 1 mm", height="T + 2 mm",
      center=[f"{s}*wheel_x","0","T/2"], operation="cut", targets=["Plate_Bottom"], name=f"WheelSlot_{'R' if s>0 else 'L'}")
# posts
lower=[(3,2),(-3,2),(3,-2),(-3,-2)]; upper=[(2,3),(-2,3),(2,-3),(-2,-3)]
k=1
for pts,z0,h,tag in [(lower,"T","H1","L"),(upper,"2*T + H1","H2","U")]:
    for n,(i,j) in enumerate(pts,1):
        nm=f"Post_{tag}{n}"
        c("solid.box", length="post", width="post", height=h, center=[f"{i}*P",f"{j}*P",f"{z0} + {h}/2"],
          operation="new", body_name=nm, name=nm)
        c("solid.cylinder", diameter="2.5 mm", height=h, base=[f"{i}*P",f"{j}*P",z0], operation="cut", targets=[nm], name=nm+"_Bore")
# right side drive: motor, shaft, bracket, wheel
inner="wheel_x - wheel_w/2"          # wheel inner face x
mx_out=f"{inner} - gap"               # motor outer face
c("solid.box", length="mot_t", width="mot_l", height="mot_h",
  center=[f"{mx_out} - mot_t/2", "mot_l/2 - shaft_off", "T + mot_h/2"], operation="new", body_name="Motor_R", name="Motor_R")
c("solid.cylinder", diameter="5.4 mm", height="gap", axis="X", base=[mx_out,"0","T + mot_h/2"], operation="join", targets=["Motor_R"], name="Shaft_R")
bw=f"{mx_out} - mot_t"   # motor inner face x
c("solid.box", length="3 mm", width="24 mm", height="27 mm", center=[f"{bw} - 1.5 mm","0","T + 13.5 mm"], operation="new", body_name="Bracket_R", name="Bracket_R")
c("solid.box", length=f"{bw} - 3 mm - 14 mm", width="24 mm", height="3 mm", center=[f"(14 mm + {bw} - 3 mm)/2","0","T + 1.5 mm"], operation="join", targets=["Bracket_R"], name="BracketFlange_R")
c("solid.cylinder", diameter="hole_d", height="3 mm", base=["P","0","T"], operation="cut", targets=["Bracket_R"], name="BracketHole_R")
c("solid.cylinder", diameter="wheel_d", height="wheel_w", axis="X", base=[inner,"0","T + mot_h/2"], operation="new", body_name="Wheel_R", name="Wheel_R")
c("solid.mirror", bodies=["Motor_R","Bracket_R","Wheel_R"], plane="YZ", name="Mirror_Drive")
for a,b in [("Motor_R (2)","Motor_L"),("Bracket_R (2)","Bracket_L"),("Wheel_R (2)","Wheel_L")]:
    c("body.rename", body=a, name=b)
# casters
drop="wheel_d/2 - mot_h/2 - T"
for s,nm in [(3,"Caster_F"),(-3,"Caster_B")]:
    c("solid.cone", radius="6 mm", top_radius="12.5 mm", height=drop, base=["0",f"{s}*P",f"-({drop})"], operation="new", body_name=nm, name=nm)
json.dump({"commands":C}, OUT.open("w"), indent=1)
# expected volume
pi=math.pi; T=2.5
hole=pi*1.75**2*T; plate=pi*80**2*T
V = 2*(plate-45*hole) + (plate-5600-39*hole)
post=100*60-pi*1.25**2*60
V += 8*post
V += 2*(18.8*70*22.5+pi*2.7**2*2)
bw=57-6-2-18.8
V += 2*(3*24*27 + (bw-3-14)*24*3 - pi*1.75**2*3)
V += 2*pi*32.5**2*12
h=18.75; V += 2*pi*h/3*(12.5**2+12.5*6+36)
print(len(C), round(V,1), "bracket inner x", bw)
