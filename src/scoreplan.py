"""凌水流光 · 60 bars. Main cue in D, 4/4, quarter = 80.
All figures correspond to original composition and orchestration.
Each harmony stores open LH piano/bass, middle, two colour tones and top;
the last three voices are the separate bowing lines for the string section.
"""
from samplerfetch import midi
CH={
 'D': ('D2 A2 D3 F#3 A3 E4 F#4','D2 A3 F#4'),
 'D6':('D2 A2 D3 F#3 B3 D4 E4','D2 B3 E4'),
 'Ds':('D2 A2 E3 A3 D4 E4 A4','D2 A3 E4'),
 'A3':('C#2 A2 C#3 E3 A3 C#4 E4','C#2 A3 E4'),
 'B': ('B1 F#2 D3 F#3 A3 D4 F#4','B2 F#3 D4'),
 'B9':('B1 F#2 D3 A3 C#4 D4 F#4','B2 A3 C#4'),
 'BmA':('A1 F#2 B2 D3 F#3 B3 D4','A2 F#3 D4'),
 'F': ('F#2 C#3 E3 A3 C#4 E4 A4','F#2 A3 C#4'),
 'Fa':('A1 E2 C#3 F#3 A3 C#4 E4','A2 F#3 C#4'),
 'G': ('G1 D2 B2 D3 G3 B3 D4','G2 B3 D4'),
 'G7':('G1 D2 B2 F#3 A3 D4 F#4','G2 B3 F#4'),
 'G9':('G1 D2 B2 D3 A3 B3 D4','G2 A3 D4'),
 'Gb':('B1 G2 D3 G3 B3 D4 G4','B2 G3 D4'),
 'Df':('F#1 D2 A2 D3 A3 D4 E4','F#2 A3 D4'),
 'Da':('A1 D2 A2 D3 F#3 A3 E4','A2 F#3 D4'),
 'E': ('E2 B2 E3 G3 B3 D4 F#4','E2 G3 B3'),
 'E9':('E2 B2 D3 F#3 G3 B3 E4','E2 G3 D4'),
 'Eg':('G1 E2 B2 E3 G3 B3 E4','G2 B3 E4'),
 'A': ('A1 E2 C#3 E3 A3 C#4 E4','A2 C#4 E4'),
 'A9':('A1 E2 B2 E3 A3 C#4 E4','A2 B3 E4'),
 'As':('A1 E2 D3 E3 G3 A3 D4','A2 G3 D4'),
 'Gs':('A1 E2 B2 D3 G3 B3 D4','A2 B3 D4'),
 'C': ('C2 G2 D3 E3 G3 C4 E4','C2 G3 E4'),
 'B7':('B1 F#2 D#3 F#3 A3 D#4 F#4','B2 A3 D#4'),
}
NOTES={k:([midi(v)for v in a.split()],[midi(v) for v in b.split()])for k,(a,b)in CH.items()}
# Each entry has a bar, the overall dynamic, a motif for the hand or soloist,
# and optional alternate instrumentation. Durations are in eighths.
PERIODS=[
 # A. Dawn. The high fourth returns in the close.
 ('Ds',.57,'-2 A41 D52 E51 F#52','p'),
 ('G7',.62,'B43 A41 F#42 E42','p'),
 ('D',.65,'D43 F#41 A42 E52','p'),
 ('A3',.62,'C#53 B41 A43 -1','p'),
 ('B',.72,'F#41 A41 B42 D53 C#51','p'),
 ('Fa',.61,'A42 E52 C#52 A42','p'),
 ('G7',.61,'B42 D52 F#52 E51 D51','h'),
 ('Df',.74,'A43 F#41 E42 D42','p'),
 # B. A walk through the arch and the rising atrium
 ('E',.74,'G42 B41 D51 F#53 E51','p'),
 ('A9',.75,'E54 C#52 B41 A41','p'),
 ('D',.75,'D52 E51 F#52 E51 A42','f'),
 ('A3',.68,'C#53 E51 B42 A42','f'),
 ('B9',.76,'B43 D51 F#53 A51','p'),
 ('G9',.76,'G52 F#51 E51 D53 -1','p'),
 ('E9',.78,'B41 D51 E52 F#52 G52','f'),
 ('Gs',.72,'A53 E52 D52 -1','f'),
 # C. Two circular ceilings and the garden
 ('G7',.65,'-1 D51 B41 A41 F#43 -1','h'),
 ('A3',.66,'E43 C#51 E52 A52','h'),
 ('D6',.72,'F#53 E51 D52 B42','p'),
 ('Df',.77,'A43 D51 E52 F#52','p'),
 ('G7',.8,'G52 B41 D51 A43 B41','v'),
 ('A9',.81,'C#52 E52 F#51 E52 -1','v'),
 # D. Towing tank, then the rotor crosses the frame
 ('B',.73,'B42 D52 F#52 D52','p'),
 ('F',.75,'C#52 A42 E53 C#51','p'),
 ('G9',.81,'B42 A41 B41 D52 E52','p'),
 ('As',.87,'E52 D52 A43 B41','v'),
 ('B9',.92,'F#52 D52 B42 F#42','v'),
 ('A3',.96,'E51 F#51 A52 E52 C#52','v'),
 # E. Red arc, lake and reflections
 ('D',1.04,'D53 E51 F#52 A52','v'),
 ('G7',.96,'B53 A51 F#52 D52','v'),
 ('B',.88,'F#53 D51 B42 A42','p'),
 ('Fa',.84,'C#52 A42 F#43 -1','p'),
 ('G9',.73,'-1 B41 D52 A42 G42','h'),
 ('Df',.62,'F#42 A42 E53 D51','p'),
 ('E9',.59,'B43 G41 E42 B42','h'),
 ('As',.58,'D53 E51 A43 -1','p'),
 # F. Two black swans, melody reflected at a tenth
 ('D6',.72,'A42 D52 E51 F#53','f'),
 ('A3',.74,'E52 C#52 B43 -1','f'),
 ('B9',.77,'-1 F#41 B41 D51 F#52 E52','p'),
 ('G7',.74,'D53 B41 A43 -1','p'),
 # G. Amber leaves, a thinner, plucked orchestration 
 ('E',.7,'G42 E41 B41 D52 G42','p'),
 ('Gb',.68,'B42 D52 G52 F#51 D51','p'),
 ('D',.76,'E52 F#52 A52 D52','h'),
 ('A3',.79,'C#53 A41 E53 -1','f'),
 ('B',.89,'B41 D51 F#52 A52 B52','f'),
 # H. Athletics and library
 ('G',.99,'G52 D52 B43 D51','v'),
 ('D',1.08,'F#53 A51 E52 D52','v'),
 ('A3',.99,'E51 F#51 A53 E51 C#52','v'),
 ('B9',.94,'B42 F#51 A51 D52 C#52','p'),
 ('G7',.9,'B43 D51 A42 F#42','p'),
 ('E9',.75,'E42 G42 B41 D51 E52','p'),
 ('As',.61,'D52 E52 A43 -1','p'),
 # I. The concert piano, hall and dusk
 ('D',.82,'D51 E51 F#52 A43 F#41','p'),
 ('A3',.92,'E42 A42 C#52 E52','p'),
 ('B9',1.06,'F#53 A51 B52 F#52','v'),
 ('G9',1.03,'G52 F#51 E51 D53 A41','v'),
 ('E9',.89,'B42 D52 G52 F#52','p'),
 ('A',.81,'E53 C#51 A42 E42','p'),
 ('D',.76,'D44 F#41 A41 D52','p'),
 ('D6',.52,'A44 -4','h'),
]
assert len(PERIODS)==60
def melody(bar):
 harmony,dynamic,phrase,lead=PERIODS[bar]
 offset=0
 for raw in phrase.split():
  n=raw[:-1];units=int(raw[-1])
  if n!='-':yield offset*.5,midi(n),units*.5
  offset+=units
 assert offset==8,(bar+1,phrase,offset)
if __name__=='__main__':
 for b in range(60):list(melody(b))
 print('OK',len(PERIODS),sum(len(list(melody(bar)))for bar in range(60)))

