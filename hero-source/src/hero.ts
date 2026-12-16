import { DeviceRenderer } from './lib/device';
import { initialProject } from './lib/project';
const root=document.querySelector<HTMLElement>('.hero-showcase')!;
const host=root.querySelector<HTMLElement>('.duo-canvas')!;
const stage=root.querySelector<HTMLElement>('.hero-device-stage')!;
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
let start=performance.now(), visible=true;
root.addEventListener('passfolio:devicechange',()=>{start=performance.now()});
new IntersectionObserver(entries=>visible=entries[0].isIntersecting).observe(stage);
const p=initialProject(); p.demo=false;p.scene='fold';p.view.transparent=true;p.view.scale=1.22;p.view.yaw=0;p.view.pitch=0;
const page=p.pages[0];
for(const [slot,file,w,h] of [['outer','duo-outer.png',1398,2034],['landscape',root.dataset.heroInner || 'duo-immersive.png',Number(root.dataset.heroInnerWidth)||2853,Number(root.dataset.heroInnerHeight)||2007]] as const){page.slots[slot].asset={name:file,data:root.dataset.heroAssets ? new URL(root.dataset.heroAssets+'/'+file,document.baseURI).href : new URL('./hero/'+file,import.meta.url).href,width:w,height:h,source:'simulator'};page.slots[slot].fit='contain';}
const ease=(x:number)=>x*x*(3-2*x);
async function main(){const renderer=new DeviceRenderer();await renderer.prepare(p,page);let last=0;
function frame(now:number){requestAnimationFrame(frame);if(!visible||document.hidden||now-last<33)return;last=now;const t=((now-start)/1000)%14;let open=t<3?0:t<5.5?ease((t-3)/2.5):t<10.5?1:t<13?1-ease((t-10.5)/2.5):0;if(reduced.matches)open=1;p.view.open=open;if(root.dataset.kind==='iphone')return;const dpr=Math.min(Math.max(devicePixelRatio,1.75),2);host.appendChild(renderer.draw(p,Math.round(stage.clientWidth*dpr),Math.round(stage.clientHeight*dpr)));host.classList.add('is-ready');}
requestAnimationFrame(frame);}
main().catch(e=>console.warn('Duo preview unavailable',e));
