// Smoke check for pack/kubejs/server_scripts/worldforge_logic.js under Node with a mocked world.
// Run: node slice-01/tools/logic_check.js slice-01/pack/kubejs/server_scripts/worldforge_logic.js
// Mocks only what the logic touches; it does not replace a game test.
const fs=require('fs'), vm=require('vm')
const fns={}; let world={}, gt=1000
const key=(x,y,z)=>`${x},${y},${z}`
function block(x,y,z){const id=world[key(x,y,z)]||'minecraft:air';return {id,x,y,z,dimension:'minecraft:overworld',
 offset:(a,b,c)=>block(x+a,y+b,z+c),blockState:{hasTag:t=>(t=='worldforge:collector_vane'&&id=='worldforge:collector_vane')||(t=='worldforge:void_transparent'&&id=='worldforge:collector_vane')},
 level:{levelData:{gameTime:gt},server:{persistentData:pd}}}}
function Tag(){const m={};return{getInt:k=>m[k]|0,putInt:(k,v)=>m[k]=v,getLong:k=>m[k]|0,putLong:(k,v)=>m[k]=v,putDouble:(k,v)=>m[k]=v,getString:k=>m[k]||'',putString:(k,v)=>m[k]=v,contains:k=>k in m,_m:m}}
const pd=Tag()
function stack(id,count,t){return {id,count:count||0,maxStackSize:64,isEmpty(){return !this.count},customData:t===undefined?null:{contains:()=>true,getLong:()=>t},toItemString:()=>`'${id}'`}}
function machine(){const slots={},tanks={flux:0},data=Tag();return{data,slots,tanks,
 getItemStored:s=>slots[s]||stack('minecraft:air',0),getFluidCapacity:()=>8000,getFluidStored:t=>({amount:tanks[t]}),
 addFluidToTank:(t,f)=>{tanks[t]+=f.amount},removeItemFromSlot:(s,n)=>{slots[s].count-=n},
 addItemToSlot:(s,it)=>{if(!slots[s]||!slots[s].count)slots[s]=it;else if(slots[s].id==it.id)slots[s].count+=it.count;return stack('air',0)}}}
const ctx=(x,y,z,m)=>({block:block(x,y,z),machine:m,error:t=>({err:t})})
const sandbox={CustomMachineryEvents:{recipeFunction:(id,f)=>fns[id]=f},Text:{of:s=>s},
 Fluid:{of:(id,a)=>({amount:a})},Item:{of:(s,n)=>stack(s.split('[')[0],n||1,(s.match(/wf_t:(\d+)/)||[])[1]*1)},console}
vm.createContext(sandbox); vm.runInContext(fs.readFileSync(process.argv[2],'utf8'),sandbox)
// floor: 9x9 solid at y=0 around origin
for(let x=-4;x<=4;x++)for(let z=-4;z<=4;z++)world[key(x,0,z)]='floor'
const A=machine(); const r1=fns.wf_collector_start(ctx(4,1,0,A)); fns.wf_collector_end(ctx(4,1,0,A))
console.log('edge, no vanes', r1, A.tanks.flux)
// 5 vanes east of A over void
for(let i=0;i<5;i++) world[key(6,1,i-2)]='worldforge:collector_vane'
gt+=200; A.tanks.flux=0; fns.wf_collector_start(ctx(4,1,0,A)); fns.wf_collector_end(ctx(4,1,0,A)); console.log('5 vanes tier1', A.tanks.flux, A.data._m.vanes_found)
A.slots.tuner=stack('worldforge:collector_tuner',1); gt+=200; A.tanks.flux=0; fns.wf_collector_start(ctx(4,1,0,A)); fns.wf_collector_end(ctx(4,1,0,A)); console.log('5 vanes tier2', A.tanks.flux)
const B=machine(); console.log('B too close', fns.wf_collector_start(ctx(6,1,3,B)))
const C=machine(); console.log('C far', fns.wf_collector_start(ctx(20,1,0,C)))
const D=machine(); console.log('D cap', fns.wf_collector_start(ctx(40,1,0,D)))
// forge
const F=machine(); console.log('forge empty', fns.wf_forge_diagnose(ctx(0,1,0,F)))
F.slots.a=stack('worldforge:forged_stone',6);F.slots.b=stack('worldforge:ferrous_lode',1);F.slots.c=stack('worldforge:cupric_lode',1)
F.slots.charge=stack('worldforge:crust_charge',1,gt-2000)
console.log('stale', fns.wf_forge_start(ctx(0,1,0,F)), F.slots.dross_out)
const P=machine(); fns.wf_charge_end(ctx(0,1,0,P)); F.slots.charge=P.slots.out1
console.log('fresh start', fns.wf_forge_start(ctx(0,1,0,F)), 'diag', fns.wf_forge_diagnose(ctx(0,1,0,F)))
