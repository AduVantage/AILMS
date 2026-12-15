'use client'
import {useState,useEffect} from 'react'

type Control={label:string,min:number,max:number,initial:number}
type Lesson={id:string,course:string,revision:number,title:string,topic:string,goal:string,body:string,formula:string,instruction:string,activity:{kind:string,controls:Control[]},check:{question:string,unit:string,hint:string}}
type Progress={version:number,revision:number,step:number,x:number,y:number,note:string}
type Attempt={lesson:string,correct:boolean,answer:number,assisted:boolean}
type User={name:string,saved:Record<string,Progress>,results:Attempt[]}

async function request(path:string, data?:object, method=data?'POST':'GET'){
  const response=await fetch('/api/'+path,{method,headers:{'Content-Type':'application/json','X-Academy':'1'},body:data?JSON.stringify(data):undefined,cache:'no-store'})
  if(response.status===401 && path==='me')return null
  const value=await response.json()
  if(!response.ok)throw Object.assign(Error(typeof value.detail==='string'?value.detail:'Check the fields and try again.'),{status:response.status})
  return value
}

function Drawing({kind,x,y}:{kind:string,x:number,y:number}){
  const r=88/(y*y)
  return <svg className={'art '+kind} viewBox="0 0 360 204" aria-hidden="true">
    <defs><pattern id={'dots-'+kind} width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="6" cy="6" r="1" fill="currentColor" opacity=".23"/></pattern></defs>
    <rect width="360" height="204" fill={'url(#dots-'+kind+')'}/>
    {kind==='margins'?<g>
      {[42,76,54,106,92,135].map((h,i)=><g key={i}><path d={'M'+(56+i*43)+' 170v-'+h+'h29v'+h+'Z'} fill="#143b38"/><rect x={56+i*43} y={170-h} width="29" height={h*Math.min(y/x,1)} fill="#f3693e"/></g>)}
      <path d="M45 170H315 M48 109L113 58L162 76L262 20M242 19L262 20L257 39" stroke="#143b38" strokeWidth="3" fill="none"/>
    </g>:kind==='motion'?<g>
      <path d="M32 151H329 M46 116h70M64 99h42M90 82h25" stroke="#143b38" strokeWidth="3"/>
      <g transform={'translate('+Math.min(70,x/y*4)+' 0)'}>
        <rect x="119" y="92" rx="7" width="107" height="43" fill="#143b38"/>
        <rect x="139" y={92-y*2} width="67" height={y*2} fill="#fff7db"/>
        {[140,205].map(v=><circle key={v} cx={v} cy="139" r="11" stroke="#143b38" strokeWidth="5" fill="#fff7db"/>)}
        {x>0&&<path d={'M128 43h'+(28+x*1.4)+'l-10 -9m10 9l-10 9'} stroke="#143b38" strokeWidth="4" fill="none"/>}
      </g>
    </g>:<g transform="translate(180 170)">
      <path d="M-150 0H150 M0 -148V19" stroke="#a2c5bd"/>
      <path d={'M-140 -'+(49*r)+'Q0 '+(49*r)+' 140 -'+(49*r)} stroke="#ddf19b" strokeWidth="4" fill="none"/>
      <g transform={'translate('+20*x+' '+(-x*x*r)+') rotate('+Math.atan(-2*x*r/20)*180/Math.PI+')'}><path d="M-148 0H148" stroke="#ff875d" strokeWidth="3"/><circle r="7" fill="white"/></g>
    </g>}
  </svg>
}

function Session({done,close}:{done:(user:User)=>void,close:()=>void}){
  const [register,set]=useState(false),[error,fail]=useState(''),[busy,wait]=useState(false)
  return <div className="veil"><form className="dialog" role="dialog" aria-modal="true" aria-label="Learner access" onSubmit={async e=>{
    e.preventDefault();wait(true);fail('')
    try{await request('auth/'+(register?'register':'login'),Object.fromEntries(new FormData(e.currentTarget)));done(await request('me'))}
    catch(err){fail((err as Error).message)}finally{wait(false)}
  }}>
  <button type="button" aria-label="Close" className="close" onClick={close}>×</button>
  <span className="tag">AduVantage</span><h2>{register?'Create account':'Welcome back'}</h2>
  <label>Username<input autoFocus name="name" required pattern="[a-zA-Z0-9_\-]{3,32}" autoComplete="username"/></label>
  <label>Password<input type="password" required name="password" minLength={10} maxLength={128} autoComplete={register?'new-password':'current-password'}/></label>
  <small>Use a test username and a unique password of 10 or more characters.</small>
  {error&&<p role="alert">{error}</p>}
  <button className="primary" disabled={busy}>{register?'Create account':'Sign in'}</button>
  <button type="button" onClick={()=>{set(!register);fail('')}}>{register?'Already registered? Sign in':'Create a test account'}</button>
  </form></div>
}

export default function Academy(){
  const [list,items]=useState<Lesson[]>([]),[user,login]=useState<User|null>(null)
  const [lesson,open]=useState<Lesson|null>(null),[auth,show]=useState(false)
  const [mine,filter]=useState(false),[error,fail]=useState('')
  useEffect(()=>{Promise.all([request('catalogue'),request('me')]).then(([a,b])=>{
    items(a.sort((l:Lesson,r:Lesson)=>['margins','motion','gradient'].indexOf(l.id)-['margins','motion','gradient'].indexOf(r.id)));login(b)
  }).catch(()=>fail('The academy is unavailable. Check the API connection and reload.'))},[])
  const seen=(l:Lesson)=>user?.results.some(r=>r.lesson===l.id)||user?.saved[l.id]
  const passed=(l:Lesson)=>user?.results.some(r=>r.lesson===l.id&&r.correct)
  const courses=mine?list.filter(seen):list
  function home(tab:boolean){
    if(tab&&!user){show(true);return}
    open(null);filter(tab)
  }
  return <>
    <header><nav>
      <button className="brand" onClick={()=>home(false)}><svg viewBox="0 0 40 36" width="36"><path d="M1 34 17 2h8L10 34Z M15 34 27 10l12 24h-9l-3-7-3 7Z" fill="#ef6237"/></svg>AduVantage</button>
      <button className={!mine?'selected':''} onClick={()=>home(false)}>Explore</button>
      <button className={mine?'selected':''} onClick={()=>home(true)}>My learning</button>
      {user?<button className="account" onClick={async()=>{try{await request('logout',{});login(null);home(false)}catch{fail('Could not sign out. Please retry.')}}}>Sign out</button>:<button className="account" onClick={()=>show(true)}>Sign in ↗</button>}
    </nav></header>
    <main>{error&&<p role="alert">{error}</p>}
    {lesson?<Workspace key={lesson.id} l={lesson} user={user} refresh={login} back={()=>open(null)} authorize={()=>show(true)}/>:<>
      <div className="intro"><div><span className="tag">{mine?user?.name:'Interactive learning'}</span>
      <h1>{mine?'My learning':'Explore lessons'}</h1>
      <p>{mine?'Return to a saved experiment or review a knowledge check.':'Work through a concept, change the variables and check your understanding.'}</p></div>
      {user&&<div className="stat"><strong>{list.filter(passed).length} / {list.length}</strong> checks passed</div>}</div>
      <div className="grid">{courses.map(l=><article key={l.id}>
        <Drawing kind={l.activity.kind} x={l.activity.controls[0].initial} y={l.activity.controls[1].initial}/>
        <div className="card"><span className="tag">{l.course}</span><h2>{l.title}</h2><p>{l.goal}</p>
        <button onClick={()=>open(l)}>{passed(l)?'Review lesson':seen(l)?'Resume lesson':'Start lesson'} <span>↗</span></button></div>
      </article>)}</div>
      {!courses.length&&!error&&(mine?<button className="primary" onClick={()=>home(false)}>Explore your first lesson →</button>:<p>Loading lessons…</p>)}
    </>}</main>
    {auth&&<Session close={()=>show(false)} done={u=>{login(u);show(false)}}/>}
  </>
}

type Wallet={provider:'off'|'demo'|'deepseek'|'openmaic',remaining:number,available:boolean}

function Tutor({lesson,context,busy,wait,assist,count}:{lesson:string,context:Pick<Progress,'x'|'y'|'step'|'revision'>,busy:boolean,wait:(b:boolean)=>void,assist:()=>void,count:number}){
  const [wallet,setWallet]=useState<Wallet|null>(null)
  const [question,write]=useState(''),[reply,show]=useState(''),[error,fail]=useState('')
  const [pending,setPending]=useState(false)
  const [retry,setRetry]=useState('')
  useEffect(()=>{setRetry('');show('');fail('')},[context.x,context.y,context.step,count])
  useEffect(()=>{
    let active=true
    request('tutor').then(w=>{if(active)setWallet(w)}).catch(()=>{if(active)fail('Tutor unavailable. Prepared hints remain available in Check.')})
    return ()=>{active=false}
  },[])
  if(!wallet)return error?<p role="status">{error}</p>:null
  if(wallet.provider==='off')return <p>Live tutoring is off. Find a prepared hint in Check.</p>
  const demo=wallet.provider==='demo'
  return <form className="tutor" onSubmit={async e=>{
    e.preventDefault()
    if(!question.trim()||busy)return
    const request_id=retry||crypto.randomUUID()
    wait(true);setPending(true);fail('');show('');setRetry(request_id)
    try{
      const result=await request('tutor/'+lesson,{...context,provider:wallet.provider,question,request_id})
      setWallet(result);show(result.reply);assist();setRetry('');write('')
    }catch(e){
      fail((e as Error).message)
      if((e as {status?:number}).status===503)setRetry('')
      try{setWallet(await request('tutor'))}catch{/* keep the same request ID for a safe retry */}
    }finally{wait(false);setPending(false)}
  }}>
    <span className="tag">Lesson tutor</span>
    <h3>{demo?'Simulation':wallet.provider==='deepseek'?'DeepSeek':'OpenMAIC'}</h3>
    <p>{demo?'Prepared guidance only. No AI call.':'Shares your question, lesson, controls and latest attempt with the service. Use synthetic data only. AI can make mistakes.'}</p>
    <small>{wallet.remaining} test credits left · No payment</small>
    {wallet.available&&wallet.remaining>0?<>
      <label>Your question<input required maxLength={600} value={question} disabled={busy} onChange={e=>{write(e.target.value);setRetry('')}} placeholder="What should I try next?"/></label>
      <button className="primary" disabled={!question.trim()||busy}>{pending?'Working…':retry?'Retry same request':'Ask for 1 test credit'}</button>
    </>:<p>Pilot limit reached. You can still use the hint in Check.</p>}
    {error&&<p role="alert">{error}</p>}
    {reply&&<p className="guidance" role="status">{reply}</p>}
  </form>
}

function Workspace({l,user,refresh,authorize,back}:{l:Lesson,user:User|null,refresh:(u:User)=>void,authorize:()=>void,back:()=>void}){
  const [coached,coach]=useState(false)
  const [a,b]=l.activity.controls
  const start=user?.saved[l.id]||{x:a.initial,y:b.initial,step:0,note:'',version:0,revision:l.revision}
  const [state,update]=useState<Progress>(start),[message,report]=useState(''),[busy,wait]=useState(false)
  const [hint,reveal]=useState(false),[value,input]=useState(''),[result,mark]=useState<Attempt|null>(null)
  const {step,x,y}=state
  const kind=l.activity.kind
  const output=kind==='motion'?Number((x/y).toFixed(3))+' m/s²':kind==='gradient'?String(2*x):Number((100*(x-y)/x).toFixed(1))+'%'
  const count=user?.results.filter(q=>q.lesson===l.id).length||0
  function change(p:Partial<Progress>){update({...state,...p});report('Unsaved changes')}
  async function save(){
    if(!user){authorize();return}
    wait(true)
    try{
      const next={...state,...await request('checkpoints/'+l.id,state,'PUT')}
      update(next);refresh({...user,saved:{...user.saved,[l.id]:next}});report('Progress saved')
    }catch(e){report((e as Error).message)}finally{wait(false)}
  }
  return <section>
    <button className="back" onClick={back}>← Lessons</button>
    <div className="split"><div className="paper">
    <span className="tag">{l.course} / {l.topic}</span><h1>{l.title}</h1>
    <div className="steps">{['Learn','Experiment','Check'].map((label,i)=><button key={i} className={step===i?'selected':''} disabled={busy} onClick={()=>change({step:i})}>{i+1}. {label}</button>)}</div>
    {step===0&&<><p className="lead">{l.goal}</p><p>{l.body}</p><div className="formula">{l.formula}</div></>}
    {step===1&&<>
      <p>{l.instruction}</p>
      <div className="experiment"><Drawing kind={kind} x={x} y={y}/><div>
      <span className="tag">{kind==='motion'?'Acceleration':kind==='gradient'?'Gradient':'Gross margin'}</span>
      <output>{output}</output>
      {[a,b].map((c,i)=><label key={i}>{c.label} <b>{i?y:x}</b><input aria-label={c.label} type="range" disabled={busy} min={c.min} max={c.max} value={i?y:x} onChange={e=>change({[i?'y':'x']:Number(e.target.value)})}/></label>)}
      <button disabled={busy} onClick={()=>change({x:a.initial,y:b.initial})}>Reset values ↺</button></div></div>
    </>}
    {step<2?<button className="primary" disabled={busy} onClick={()=>change({step:step+1})}>{step===0?'Try the experiment':'Check understanding'} →</button>:
    <form onSubmit={async e=>{
      e.preventDefault()
      if(!user){authorize();return}
      wait(true)
      try{
        const r=await request('attempts/'+l.id,{revision:l.revision,request_id:crypto.randomUUID(),answer:Number(value),assisted:hint||coached})
        mark(r);refresh({...user,results:[{lesson:l.id,...r},...user.results]});report('Attempt recorded')
      }catch(e){report((e as Error).message)}finally{wait(false)}
    }}>
    <p className="lead">{l.check.question}</p>
    <label>Your answer ({l.check.unit})<input required type="number" step="any" value={value} onChange={e=>{input(e.target.value);mark(null)}}/></label>
    {hint?<p>{l.check.hint}</p>:<button type="button" onClick={()=>reveal(true)}>Show a prepared hint</button>}
    {result&&<p role="status">{result.correct?'Correct. You passed this check.':'Try again. Review the formula or use the hint.'}</p>}
    <div><button className="primary" disabled={busy||!!result?.correct}>{user?'Submit answer':'Sign in to submit'}</button></div>
    </form>}
    </div>
    <aside><span className="tag">Lesson notebook</span><h3>My notes</h3>
    <textarea aria-label="My notes" placeholder="Capture a question or observation…" value={state.note} maxLength={3000} disabled={busy} onChange={e=>change({note:e.target.value})}/>
    <button className="account" disabled={busy} onClick={save}>{user?'Save progress':'Sign in to save'}</button>
    <p role="status">{message||'Save your notes, current step and experiment values before leaving.'}</p>
    {user&&<small>Practice attempts · {count}</small>}
    {user&&<Tutor key={user.name} count={count} lesson={l.id} context={{x,y,step,revision:l.revision}} busy={busy} wait={wait} assist={()=>coach(true)}/>}
    </aside></div>
  </section>
}
