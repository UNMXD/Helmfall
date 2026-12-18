// node mstat.js ENGINE N : self-play, count Mage pulls
const E=require(process.argv[2]);const N=+process.argv[3];
let moves=0,draws=0,kills=0,qkills=0,dist={},w=0,b=0,d=0,L=[],decisiveByPull=0;
for(let g=0;g<N;g++){E.setRing(0);E.setPyre(false);let B=E.initialBoard().map(r=>r.slice());
 let t='w',seen={},p=0,res=null,lastPull=false;const rnd=2+g%3;
 while(p<300){const ms=E.playableMoves(B,t,seen);if(!ms.length){res='d';break;}E.setSearchPly(p);
  const mv=p<rnd?ms[Math.floor(Math.random()*ms.length)]:E.simPickMove(B,t,seen,2,4,Math.random);
  moves++;lastPull=false;
  if(mv.kind==='draw'){draws++;lastPull=true;const fr=mv.fromR!==undefined?mv.fromR:mv.r,fc=mv.fromC!==undefined?mv.fromC:mv.c;
   const k=Math.max(Math.abs(mv.targetR-fr),Math.abs(mv.targetC-fc));dist[k]=(dist[k]||0)+1;
   const tp=B[mv.targetR][mv.targetC];if(mv.falls){kills++;if(tp&&tp.type==='queen')qkills++;}}
  B=E.applyMove(B,mv).board;p++;
  if(p%E.CRUMBLE_EVERY===0&&E.getRing()<E.MAX_RING&&!E.winnerOf(B)){E.setRing(E.getRing()+1);const c=E.crumble(B);B=c.board;seen={};const q=c.fallen.filter(f=>f.type==='queen');if(q.length===2){res='d';break;}if(q.length===1){res=q[0].color==='w'?'b':'w';break;}}
  if(p===40&&!E.winnerOf(B)){E.setPyre(true);seen={};if(B[4][4]){B=B.map(r=>r.slice());B[4][4]=null;}}
  const wn=E.winnerOf(B);if(wn){res=wn;if(lastPull)decisiveByPull++;break;}t=t==='w'?'b':'w';const k=E.boardKey(B,t);seen[k]=(seen[k]||0)+1;}
 if(!res)res='d';L.push(Math.ceil(p/2));if(res==='w')w++;else if(res==='b')b++;else d++;}
L.sort((a,b)=>a-b);
console.log(process.argv[2].split('/').pop(),JSON.stringify({games:N,W:w,B:b,D:d,median:L[L.length>>1],pullsPerGame:+(draws/N).toFixed(1),pullShare:(draws/moves*100).toFixed(1)+'%',piecesPulledIn:kills,empressPulledIn:qkills,winsOnAPull:decisiveByPull,pullDist:dist}));
