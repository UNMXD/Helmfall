// node bal.js ENGINE N [removeType]
const E=require(process.argv[2]);const N=+process.argv[3],RM=process.argv[4]||null;
let w=0,b=0,d=0,cap=0,L=[],qply=[],hw=0,hl=0,hd=0;
for(let g=0;g<N;g++){E.setRing(0);E.setPyre(false);let B=E.initialBoard().map(r=>r.slice());const hc=g%2?'w':'b';
  if(RM){let done=false;for(let r=0;r<9&&!done;r++)for(let c=0;c<9&&!done;c++){const p=B[r][c];if(p&&p.color===hc&&p.type===RM){B[r][c]=null;done=true;}}}
  let t='w',seen={},p=0,res=null;const rnd=2+(g>>1)%3;
  while(p<300){const ms=E.playableMoves(B,t,seen);if(!ms.length){res='d';break;}E.setSearchPly(p);
    const mv=p<rnd?ms[Math.floor(Math.random()*ms.length)]:E.simPickMove(B,t,seen,2,4,Math.random);B=E.applyMove(B,mv).board;p++;
    if(p%E.CRUMBLE_EVERY===0&&E.getRing()<E.MAX_RING&&!E.winnerOf(B)){E.setRing(E.getRing()+1);const c=E.crumble(B);B=c.board;seen={};const q=c.fallen.filter(f=>f.type==='queen');if(q.length===2){res='d';break;}if(q.length===1){res=q[0].color==='w'?'b':'w';break;}}
    if(p===40&&!E.winnerOf(B)){E.setPyre(true);seen={};if(B[4][4]){B=B.map(r=>r.slice());B[4][4]=null;}}
    const wn=E.winnerOf(B);if(wn){res=wn;break;}t=t==='w'?'b':'w';const k=E.boardKey(B,t);seen[k]=(seen[k]||0)+1;}
  if(!res){res='d';cap++;}L.push(Math.ceil(p/2));if(res!=='d')qply.push(Math.ceil(p/2));
  if(res==='w')w++;else if(res==='b')b++;else d++;
  if(RM){if(res==='d')hd++;else if(res===hc)hw++;else hl++;}}
L.sort((a,b)=>a-b);qply.sort((a,b)=>a-b);const q=(A,f)=>A.length?A[Math.floor(f*(A.length-1))]:'-';
const tag=process.argv[2].split('/').pop()+(RM?' minus '+RM:'');
if(RM) console.log(tag,`short side scores ${((hw+hd/2)/N*100).toFixed(0)}% (W${hw} L${hl} D${hd})`);
else console.log(tag,JSON.stringify({games:N,whiteWins:w,blackWins:b,draws:d,capped:cap,medianMoves:q(L,.5),p90:q(L,.9),earliest10pctEmpressFall:q(qply,.1),medianDecisive:q(qply,.5)}));
