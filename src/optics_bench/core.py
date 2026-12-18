"""Core computations for ARA 1610 (standard library only)."""
import math
def compute(d):
    f=float(d.get("focal_mm",100)); o=float(d.get("object_mm",300)); n1=float(d.get("n1",1.0)); n2=float(d.get("n2",1.5)); a=float(d.get("angle_deg",30))
    if f==0 or o==0 or n1<=0 or n2<=0: raise ValueError("focal/object/index must be non-zero positive")
    if abs(1/f-1/o)<1e-12: raise ValueError("object at focal point: image at infinity")
    img=1/(1/f-1/o); s=n1*math.sin(math.radians(a))/n2
    if abs(s)>1: raise ValueError("total internal reflection: no refracted ray")
    return {"image_mm":round(img,4),"magnification":round(-img/o,4),
      "refracted_deg":round(math.degrees(math.asin(s)),4),
      "critical_deg":round(math.degrees(math.asin(n1/n2)),4) if n2>n1 else 0.0,
      "diopters":round(1000/f,4)}

DEMO_INPUT={'focal_mm': 100, 'object_mm': 300, 'n1': 1.0, 'n2': 1.5, 'angle_deg': 30}
def demo():
    return {"input":DEMO_INPUT,"result":compute(DEMO_INPUT)}
