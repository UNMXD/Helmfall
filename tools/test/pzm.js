const E=require('../eng_mage.js');
const SQ=(r,c)=>'abcdefghi'[c]+(9-r);
function build(pz){const B=E.emptyBoard();pz.pieces.forEach(([sq,t,col],i)=>{const c='abcdefghi'.indexOf(sq[0]),r=9-+sq.slice(1);B[r][c]={type:t,color:col,id:'p'+i};if(pz.pieces[i][3])B[r][c].pinned=true;});return B;}
function stones(B,col){let n=0;for(let r=0;r<9;r++)for(let c=0;c<9;c++){const p=B[r][c];if(p&&p.color===col&&p.type!=='queen'&&p.type!=='wraith'&&p.type!=='wall'&&E.haunted(B,r,c,col))n++;}return n;}
function qpin(B,col){for(let r=0;r<9;r++)for(let c=0;c<9;c++){const p=B[r][c];if(p&&p.type==='queen'&&p.color===col)return !!p.pinned;}return false;}
function count(B,col){let n=0;for(const row of B)for(const p of row)if(p&&p.color===col)n++;return n;}
function ms(B,m){return B[m.fromR][m.fromC].type+' '+m.kind+' '+SQ(m.fromR,m.fromC)+'->'+SQ(m.toR!=null?m.toR:m.targetR,m.toC!=null?m.toC:m.targetC)+(m.recall?' R':'');}
function ok(goal,B,A){
  if(goal==='win')return E.winnerOf(A)==='w';
  if(goal==='fall')return count(A,'b')<count(B,'b');
  if(goal.startsWith('stone'))return stones(A,'b')-stones(B,'b')>=+goal.split(':')[1];
  if(goal==='pinq')return qpin(A,'b')&&!qpin(B,'b');
}
function check(pz){
  E.setRing(pz.ring||0);E.setPyre(!!pz.pyre);E.setSearchPly(pz.ply||2);const B=build(pz);
  if(E.winnerOf(B))return {name:pz.name,err:'already won'};
  const M=E.playableMoves(B,'w',{});const r={name:pz.name,goal:pz.goal};
  if(pz.goal==='save'){r.threat=E.playableMoves(B,'b',{}).filter(m=>E.winnerOf(E.applyMove(B,m).board)==='b').map(m=>ms(B,m));
    r.sol=M.filter(m=>{const A=E.applyMove(B,m).board;if(E.winnerOf(A)==='b')return false;return !E.playableMoves(A,'b',{}).some(x=>E.winnerOf(E.applyMove(A,x).board)==='b');}).map(m=>ms(B,m));}
  else r.sol=M.filter(m=>ok(pz.goal,B,E.applyMove(B,m).board)).map(m=>ms(B,m));
  return r;
}
module.exports={check};
if(require.main===module){for(const pz of require(process.argv[2]))console.log(JSON.stringify(check(pz)));}
