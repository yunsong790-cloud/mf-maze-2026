import os
from collections import deque
def main():
    f='/input/'+os.listdir('/input')[0]
    data=open(f).read().split('\n')
    i=0
    T=int(data[i]); i+=1
    out=[]
    for _ in range(T):
        R,C=data[i].split(); R=int(R); C=int(C); i+=1
        grid=[]
        sr=sc=er=ec=-1
        for r in range(R):
            row=data[i]; i+=1
            grid.append(row)
            cs=row.find('S')
            if cs>=0: sr=r; sc=cs
            ce=row.find('E')
            if ce>=0: er=r; ec=ce
        dist=[[-1]*C for _ in range(R)]
        dist[sr][sc]=0
        q=deque([(sr,sc)])
        while q:
            r,c=q.popleft()
            d=dist[r][c]
            if r==er and c==ec: break
            for nr,nc in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
                if 0<=nr<R and 0<=nc<C and grid[nr][nc]!='#' and dist[nr][nc]<0:
                    dist[nr][nc]=d+1
                    q.append((nr,nc))
        out.append(str(dist[er][ec]))
    open('/output/'+os.listdir('/input')[0].replace('.in','.out'),'w').write('\n'.join(out)+'\n')
main()
