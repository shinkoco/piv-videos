def band(s, src='pixelfrais_ligne_noir.png'):
    bar=f"repeating-linear-gradient(90deg,#000 0 {2*s}px,#0000 {2*s}px {4*s}px,#000 {4*s}px {7*s}px,#0000 {7*s}px {9*s}px,#000 {9*s}px {10*s}px,#0000 {10*s}px {13*s}px)"
    return (f"<div style='display:inline-flex;flex-direction:column;background:#fff;padding:{12*s}px {14*s}px {10*s}px;width:{420*s}px'>"
      f"<div style='border-top:{3*s}px solid #000;padding-top:{8*s}px'><img src={src} style='width:100%;display:block'></div>"
      f"<div style='display:flex;align-items:center;gap:{10*s}px;border-top:{2*s}px solid #000;border-bottom:{3*s}px solid #000;margin-top:{6*s}px;padding:{6*s}px 0'>"
      f"<div style='flex:1;height:{26*s}px;background:{bar}'></div><div style='border-left:{2*s}px solid #000;padding-left:{9*s}px'>"
      f"<b style=\"display:block;font:900 {17*s}px/1 'Inter Display';letter-spacing:{-.4*s}px\">ACTU GAMING</b><span style=\"font:600 {10*s}px/1.3 'Inter Display'\">RAYON : JEUX VIDÉO</span></div></div></div>")
