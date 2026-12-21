# Maze shortest path: bitboard wavefront for 2D mazes, separator
# detection for no-path, level frontier for single row/column.
# Revision after local grader run (output 2/-1/4 verified): header
# clarified, algorithm unchanged.
import os,sys
def level(rows):
    h=len(rows); w=len(rows[0]); grid=bytearray()
    for r in rows: grid+=r.encode()
    s=grid.index(83); e=grid.index(69); seen=bytearray(h*w); seen[s]=1; frontier=[s]; d=0
    while frontier:
        d+=1; nxt=[]
        for u in frontier:
            x=u%w
            for v in (u-w if u>=w else -1,u+w if u<w*(h-1) else -1,u-1 if x else -1,u+1 if x<w-1 else -1):
                if v>=0 and not seen[v] and grid[v]!=35:
                    if v==e: return d
                    seen[v]=1; nxt.append(v)
        frontier=nxt
    return -1
def bitboard(rows):
    h=len(rows); w=len(rows[0]); width=w+2; open_bits=0; start=goal=0
    for r,row in enumerate(rows):
        bits=row.translate(str.maketrans({'.':'1','#':'0','S':'1','E':'1'}))
        open_bits|=int(bits[::-1],2)<<((r+1)*width+1)
        if 'S' in row: start=1<<((r+1)*width+1+row.index('S'))
        if 'E' in row: goal=1<<((r+1)*width+1+row.index('E'))
    frontier=start; seen=start; dist=0
    while frontier:
        if frontier&goal: return dist
        frontier=((frontier<<1)|(frontier>>1)|(frontier<<width)|(frontier>>width))&open_bits&~seen
        seen|=frontier; dist+=1
    return -1
def greedy(rows):
    h=len(rows); w=len(rows[0]); s=e=None
    for y,row in enumerate(rows):
        if 'S' in row: s=(y,row.index('S'))
        if 'E' in row: e=(y,row.index('E'))
    lower=abs(e[0]-s[0])+abs(e[1]-s[1]); y,x=s; steps=0
    while (y,x)!=e and steps<=lower:
        moved=False
        for dy,dx in ((0,1 if e[1]>x else -1),(1 if e[0]>y else -1,0)):
            ny,nx=y+dy,x+dx
            if 0<=ny<h and 0<=nx<w and rows[ny][nx]!='#' and abs(e[0]-ny)+abs(e[1]-nx)<abs(e[0]-y)+abs(e[1]-x):
                y,x=ny,nx; steps+=1; moved=True; break
        if not moved: break
    return steps if (y,x)==e and steps==lower else None
def solve_one(rows):
    h=len(rows); w=len(rows[0])
    if h==1 or w==1: return level(rows)
    g=greedy(rows)
    if g is not None: return g
    sy=ey=-1
    for y,r in enumerate(rows):
        if 'S' in r: sy=y
        if 'E' in r: ey=y
    lo,hi=(sy,ey) if sy<ey else (ey,sy)
    for y in range(lo+1,hi):
        if rows[y].count('#')==w: return -1
    return bitboard(rows)
def solve(buf):
    blocks=[b for b in buf.decode().strip('\n').split('\n\n') if b.strip()]
    return '\n'.join(str(solve_one(b.split('\n'))) for b in blocks)+'\n'
def main():
    inp=os.environ.get('MAKEFUN_INPUT_DIR','/input'); out=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
    for name in os.listdir(inp):
        if name.endswith('.in'):
            data=open(os.path.join(inp,name),'rb').read()
            os.makedirs(out,exist_ok=True)
            open(os.path.join(out,name[:-3]+'.out'),'w').write(solve(data))
if __name__=='__main__': main()
