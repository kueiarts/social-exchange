
'use strict';
const SESSION_KEY='social-exchange-local-session-083';let localSession=null,resuming=false,sessionEpoch=0;const $=id=>document.getElementById(id),legacyKey='social-exchange-instagram-040',API='/api/profile';let key=null,connected=null,activated=false;
const EXT='chrome-extension://makniehoeddgohomnlfihfahemjdhicb';const terminalMode=window.parent!==window&&new URLSearchParams(location.search).get('panel')==='1';document.body.classList.add(terminalMode?'terminal':'report');let writable=false,pendingHandle=null,detectedHandle=null,releaseWriter=null;
const fresh=()=>({name:'not connected',cash:0,reserve:1000000,accounts:{},log:[],selected:null,following:[],followProfiles:{},attention:{},burned:0});let s=fresh();let selected=s.selected,range=30,view=null,posts=[],feedWarning='',busy=false,seq=0;
// Backward-compatible extension of v0.4 local state. Keep previous observations and ledger.
s.following=Array.isArray(s.following)?s.following:[];s.followProfiles=s.followProfiles||{};s.log=Array.isArray(s.log)?s.log:[];
for(const a of Object.values(s.accounts)){a.fills=Array.isArray(a.fills)?a.fills:[];a.paperEnabled=a.paperEnabled===true;a.watched=a.watched!==false;}
let chartMode='reference', marketSort='followers', currentPage='market', feedCache=new Map(), feedRun=0;
let feedFilter="",feedLoading=false,feedLoaded=false,feedFailures=0,feedLast=0,feedWatchSignature="";
const fmt=n=>Number(n).toLocaleString('en-US'),sc=n=>(n/100).toFixed(2),esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])),today=()=>new Date().toISOString().slice(0,10),day=x=>x.slice(0,10),stamp=x=>new Date(x).toLocaleString(),safe=x=>{try{const u=new URL(x);return u.protocol==='https:'&&(/(^|\.)fbcdn\.net$|(^|\.)cdninstagram\.com$/.test(u.hostname))?u.href:''}catch{return''}},link=p=>'https://www.instagram.com/'+encodeURIComponent(p.handle)+'/',status=t=>{$('status').textContent=t;if($('orderStatus'))$('orderStatus').textContent=t};
function save(){if(!activated||!key||!writable)return;recordCapital();try{localStorage.setItem(key,JSON.stringify(s))}catch{status('Browser storage unavailable; export before closing.')}}
async function api(username){
 if(!activated)throw Error('Join with your own authorised account first.');
 if(location.protocol==='file:')throw Error('This file is not connected to the API. Open Start.command and visit http://127.0.0.1:8765/ instead.');
 const u=new URL(API,location.origin);u.searchParams.set('username',username);
 const controller=typeof AbortController==='function'?new AbortController():null;
 let timer;try{
  const opts={credentials:'same-origin',cache:'no-store'};if(controller){opts.signal=controller.signal;timer=setTimeout(()=>controller.abort(),30000)}
  let res;try{res=await fetch(u,opts)}catch(e){throw Error(e.name==='AbortError'?'Local API timed out. Try again.':'Cannot reach local API. Check that Start.command is running at http://127.0.0.1:8765/.')}
  let data;try{data=await res.json()}catch{throw Error('Local server returned a non-JSON response (HTTP '+res.status+'). Restart Start.command from the project folder.');}
  if(!res.ok||data?.error)throw Error(typeof data?.error==='string'?data.error:('API HTTP '+res.status));
  return data;
 }finally{if(timer)clearTimeout(timer)}
}
function engagement(p){const sample=(p.media?.data||[]).filter(z=>Number.isSafeInteger(z.like_count)&&z.like_count>=0&&Number.isSafeInteger(z.comments_count)&&z.comments_count>=0);return {rate:sample.length&&p.followers_count>0?sample.reduce((n,z)=>n+z.like_count+z.comments_count,0)/sample.length/p.followers_count:null,n:sample.length}}
function normal(p){if(typeof p.id!=='string'||!/^\d+$/.test(p.id)||typeof p.username!=='string'||!Number.isSafeInteger(p.followers_count)||p.followers_count<0)throw Error('Profile count unavailable');return {did:p.id,handle:p.username,name:p.name||p.username,bio:p.biography||'',avatar:safe(p.profile_picture_url),followers:p.followers_count,following:Number.isSafeInteger(p.follows_count)?p.follows_count:null,posts:Number.isSafeInteger(p.media_count)?p.media_count:null,at:p.observed_at,privacy:p.is_private===true?'private':'unverified',engagement:engagement(p)}}
