import { readFileSync, mkdtempSync, writeFileSync, rmSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import vm from 'node:vm';

const source = name => readFileSync(new URL('checks/' + name + '.js', import.meta.url), 'utf8');
const replace = (s, a, b) => { if (!s.includes(a)) throw Error('Missing patch: ' + a); return s.replace(a,b); };
const dir = mkdtempSync(join(tmpdir(), 'lemke-replay-'));
let count=0;
function run(name, data=source(name)){
  const path=join(dir, `case-${++count}.cjs`);
  console.log(`=== ${name} ===`);
  writeFileSync(path,data);
  const r=spawnSync(process.execPath,['--max-old-space-size=4096',path],{stdio:'inherit'});
  if(r.error) throw r.error;
  if(r.status !== 0) throw Error(`Failed: ${name}, status ${r.status}, signal ${r.signal}`);
}
const E={
 L:'12 23 34 45 56 67 71 36 38 47 57 58 78',
 B:'12 23 34 45 56 71 36 38 47 57 58 13',
 C:'12 23 34 45 56 71 36 38 67 78 57 58 46 48'
};
try {
  for(const n of ['42-1','09-1','13-1','13_addendum-1','13_parity-1']) run(n);
  if(!process.argv.includes('--quick')){
    for(const n of ['03-1','03_t4-1','07-1','07_t7-1','08-1','14-1','19-1','20-1','20_corner-1','20_full55-1','20_t2-1','root_t2_corner-1','25-1','27-1','43-1','44-1','49-1','49-2','49-3']) run(n);
    const s50=source('50-1'), start='let exceptions=0';
    run('mixed with B6 corrections',replace(s50,start,source('50-2')+'\n'+start));
    const patch=vm.runInNewContext(source('42_xv-1')+'\n({branch25,branch27})');
    const cnt={ B:6152, C:5900 };
    for(const g of ['B','C']){
      run('x-x '+g,replace(source('20_full55-1'),E.L,E[g]));
      run('x-v '+g,patch.branch25(g,source('25-1')));
      run('v-v with L and '+g,patch.branch27(g,source('27-1')));
      let s=replace(source('root_t2_corner-1'),E.L,E[g]);
      run('target-2 reduction '+g,replace(s,'bad.length===5830','bad.length==='+cnt[g]));
      run('target-2 heights '+g,replace(source('20_t2-1'),E.L,E[g]));
    }
  }
  console.log('PASS:',count,'replay processes');
} finally { rmSync(dir,{recursive:true,force:true}); }
