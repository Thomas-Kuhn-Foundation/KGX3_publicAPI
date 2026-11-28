"use strict";
(() => {
 const $=(q,r=document)=>r.querySelector(q), $$=(q,r=document)=>Array.from(r.querySelectorAll(q));
 const root=document.documentElement, motion=$("#motion"), reduced=window.matchMedia("(prefers-reduced-motion: reduce)");
 let paused=reduced.matches;
 function syncMotion(){root.dataset.motion=paused?"off":"on";motion.textContent=paused?"Motion off":"Motion on";motion.setAttribute("aria-pressed",String(paused));motion.title=paused?"Enable visual motion":"Pause visual motion"}
 syncMotion();motion.addEventListener("click",()=>{paused=!paused;syncMotion()});reduced.addEventListener?.("change",e=>{paused=e.matches;syncMotion()});
 const paperData={a:{title:"A longer-lasting battery",before:"The researchers use ",clue:"established battery chemistry",after:" to improve battery life without changing the accepted explanation.",stage:"01 / Normal Science",plain:"Improves an existing idea.",framing:"The paper works within an established scientific explanation."},b:{title:"A battery that defies the model",before:"Repeated experiments reveal behaviour that ",clue:"the accepted explanation cannot account for",after:". The researchers question whether the prevailing model is adequate.",stage:"03 / Model Crisis",plain:"Challenges an existing idea.",framing:"The paper questions whether the prevailing scientific explanation is adequate."}};
 const reader=$("#reader");
 function choosePaper(key){
  const d=paperData[key];if(!d)return;
  reader.dataset.paper=key;$$(".paper-choice").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.paper===key)));
  $("#paper-title").textContent=d.title;const mark=document.createElement("mark");mark.textContent=d.clue;$("#paper-summary").replaceChildren(document.createTextNode(d.before),mark,document.createTextNode(d.after));
  $("#output-stage").textContent=d.stage;$("#output-plain").textContent=d.plain;$("#output-framing").textContent=d.framing;$("#output-clue").textContent=d.clue;
  reader.classList.remove("changed");void reader.offsetWidth;reader.classList.add("changed");
 }
 $$(".paper-choice").forEach(b=>b.addEventListener("click",()=>choosePaper(b.dataset.paper)));
 const stages=[{"label":"Normal Science","plain":"Improve an idea","title":"A better battery","claim":"A new electrode extends battery life using established battery chemistry.","why":"The work improves performance without changing the underlying explanation.","highlight":"using established battery chemistry"},{"label":"Model Drift","plain":"Adjust an idea","title":"A model needs adjustment","claim":"At low temperatures, batteries behave differently than predicted. An adjustment improves the existing model.","why":"A departure emerges, but the prevailing explanation is retained.","highlight":"An adjustment improves the existing model"},{"label":"Model Crisis","plain":"Challenge an idea","title":"The model cannot explain the results","claim":"Repeated experiments reveal behaviour that the accepted battery model cannot explain.","why":"The adequacy of the prevailing explanation is called into question.","highlight":"the accepted battery model cannot explain"},{"label":"Model Revolution","plain":"Rebuild an explanation","title":"A different model of energy storage","claim":"The researchers propose a substantially different explanation of how energy moves through the battery.","why":"The work reorganises the explanation itself, rather than refining its parameters.","highlight":"a substantially different explanation"},{"label":"Paradigm Change","plain":"Rethink the framework","title":"A different framework for storage","claim":"A proposed scientific framework replaces basic assumptions about what energy storage is and how it works.","why":"The work is framed as a fundamental departure. Whether it transforms a field remains a separate question.","highlight":"replaces basic assumptions"}];
 const positions=[[190,136],[219,115],[253,98],[295,81],[350,77]];
 function chooseStage(i){
  const d=stages[i];if(!d)return;
  $$(".stage-choice").forEach(b=>b.setAttribute("aria-pressed",String(Number(b.dataset.stage)===i)));
  const [x,y]=positions[i];$("#new-cluster").setAttribute("transform","translate("+x+" "+y+")");
  $("#relationship").setAttribute("d","M172 146L"+x+" "+y);$$(".emerge").forEach((n,j)=>n.setAttribute("opacity",j<3+i*3?1:.08));
  $("#stage-index").textContent="0"+(i+1)+" / 05";$("#stage-label").textContent="0"+(i+1)+" / "+d.label;$("#stage-plain").textContent=d.plain;$("#stage-claim").textContent=d.claim;$("#stage-why").textContent=d.why;
 }
 const buttons=$$(".stage-choice");buttons.forEach((b,i)=>{b.addEventListener("click",()=>chooseStage(i));b.addEventListener("keydown",e=>{let n;if(e.key==="ArrowRight"||e.key==="ArrowDown")n=(i+1)%buttons.length;else if(e.key==="ArrowLeft"||e.key==="ArrowUp")n=(i+buttons.length-1)%buttons.length;else if(e.key==="Home")n=0;else if(e.key==="End")n=buttons.length-1;else return;e.preventDefault();buttons[n].focus();chooseStage(n)})});
 const progress=$("#progress"), nav=$$(".mast nav a[href^='#']"), sections=nav.map(a=>$(a.getAttribute("href")));let pending=false;
 function update(){pending=false;const range=document.documentElement.scrollHeight-innerHeight;progress.style.transform="scaleX("+(range>0?Math.min(1,Math.max(0,scrollY/range)):0)+")";let active=-1;sections.forEach((s,i)=>{if(s.getBoundingClientRect().top<innerHeight*.42)active=i});nav.forEach((a,i)=>{if(i===active)a.setAttribute("aria-current","location");else a.removeAttribute("aria-current")})}
 function queue(){if(!pending){pending=true;requestAnimationFrame(update)}}addEventListener("scroll",queue,{passive:true});addEventListener("resize",queue);update();
 if("IntersectionObserver" in window){const observer=new IntersectionObserver(entries=>{for(const entry of entries)if(entry.isIntersecting){entry.target.classList.add("seen");observer.unobserve(entry.target)}},{threshold:.18});observer.observe($("#evidence"))}
})();
(function benchmarkInteraction(){
 "use strict";
 const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>Array.from(r.querySelectorAll(s));
 const tabs=$$(".benchmark-tab"), panels=$$(".benchmark-panel"), next=$("#benchmark-next"), progress=$("#benchmark-progress");
 if(!tabs.length||!next||!progress)return;
 let current=0;
 function activate(i, focus=false){
  current=(i+tabs.length)%tabs.length;
  tabs.forEach((t,k)=>{t.setAttribute("aria-selected",String(k===current));t.tabIndex=k===current?0:-1;panels[k].hidden=k!==current;panels[k].classList.remove("is-new")});
  panels[current].classList.add("is-new");
  progress.textContent="EXHIBIT 0"+(current+1)+" / 04";
  next.innerHTML=current===tabs.length-1?'Return to first insight <span aria-hidden="true">↺</span>':'Next insight <span aria-hidden="true">→</span>';
  if(focus)tabs[current].focus({preventScroll:true});
 }
 tabs.forEach((t,i)=>{t.addEventListener("click",()=>activate(i));t.addEventListener("keydown",e=>{let k;if(e.key==="ArrowRight"||e.key==="ArrowDown")k=i+1;else if(e.key==="ArrowLeft"||e.key==="ArrowUp")k=i-1;else if(e.key==="Home")k=0;else if(e.key==="End")k=tabs.length-1;else return;e.preventDefault();activate(k,true)})});
 next.addEventListener("click",()=>{activate(current+1,true);if(tabs[current].getBoundingClientRect().top<85)tabs[current].scrollIntoView({block:"center",behavior:document.documentElement.dataset.motion==="off"?"instant":"auto"})});
 const coverage=$$(".coverage-choice"), states=$$(".coverage-state");
 coverage.forEach(b=>b.addEventListener("click",()=>{coverage.forEach(t=>t.setAttribute("aria-pressed",String(t===b)));states.forEach(p=>p.hidden=p.dataset.coverageState!==b.dataset.coverage)}));
 const variance={stem:{pct:"5.29",desc:"STEM saved analysis: eta squared = 0.0529."},hss:{pct:"8.7",desc:"HSS saved master chart: eta squared = 0.087."},manuscript:{pct:"13.6",desc:"HSS manuscript report: eta squared = 0.136; not reconciled with the saved chart."}};
 const choices=$$(".variance-choice");
 choices.forEach(b=>b.addEventListener("click",()=>{const v=variance[b.dataset.variance];if(!v)return;choices.forEach(t=>t.setAttribute("aria-pressed",String(t===b)));$("#variance-value").textContent=v.pct+"%";$("#variance-fill").style.setProperty("--fill",v.pct+"%");$("#variance-bar").setAttribute("aria-label",v.pct+" percent associated with stage groups");$("#variance-description").textContent=v.desc}));
})();

(()=>{const menu=document.querySelector('.tkf-menu'),nav=document.querySelector('#exhibition-nav');if(!menu||!nav)return;function close(){nav.classList.remove('open');menu.setAttribute('aria-expanded','false')}menu.addEventListener('click',()=>{const open=nav.classList.toggle('open');menu.setAttribute('aria-expanded',String(open))});nav.addEventListener('click',e=>{if(e.target.closest('a'))close()});document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open')){close();menu.focus()}});window.matchMedia('(min-width:1051px)').addEventListener?.('change',e=>{if(e.matches)close()});})();
