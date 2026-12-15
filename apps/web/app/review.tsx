'use client'
import {useEffect,useState} from 'react'
type Api=(path:string,data?:object,method?:string)=>Promise<any>
type Review={id:string,remaining:number,review:null|{lesson:string,objective:string,correct:boolean,answer:number,explanation:string}[],challenge:string,decision:string}
type Question={title:string,check:{question:string,unit:string}}
export function Mock({api,path,entries}:{api:Api,path:string,entries:{id:string,revision:number}[]}){
  const [attempt,set]=useState<Review|null|undefined>(),[error,fail]=useState('')
  const [questions,load]=useState<Question[]>([]),[remaining,tick]=useState(0)
  const [busy,lock]=useState(false)
  useEffect(()=>{
    api(path).then(set).catch(e=>fail(e.message))
  },[path,api])
  useEffect(()=>{
    if(!attempt||attempt.review||!attempt.remaining)return
    const end=Date.now()+attempt.remaining*1000
    tick(attempt.remaining)
    const timer=setInterval(()=>tick(Math.max(0,Math.ceil((end-Date.now())/1000))),500)
    Promise.all(entries.map(e=>api('lessons/'+e.id+'?revision='+e.revision))).then(load).catch(e=>fail(e.message))
    return ()=>clearInterval(timer)
  },[attempt,api])
  async function send(action:string,data:object){
    lock(true);fail('')
    try{set(await api(path+'/'+action,data))}
    catch(e){fail((e as Error).message)}
    finally{lock(false)}
  }
  const feedback=attempt?.review
  return <section className="mock"><hr/><h3>Timed practice</h3>
    {error&&<p role="alert">{error}</p>}
    {attempt===null&&<><p>Five minutes. One review per course version. Uses the lesson questions. The timer continues if you leave. Only submitted answers are saved.</p>
      <button className="account" disabled={busy} onClick={()=>send('start',{})}>Start timed practice</button></>}
    {attempt&&!feedback&&(remaining>0?<form onSubmit={e=>{
      e.preventDefault()
      send('submit',{id:attempt.id,answers:Object.fromEntries(Array.from(new FormData(e.currentTarget),([k,v])=>[k,Number(v)]))})
    }}>
      <strong>{Math.floor(remaining/60)}:{String(remaining%60).padStart(2,'0')} remaining</strong>
      {questions.map((q,i)=><label key={i}>{q.check.question} ({q.check.unit})<input required type="number" step="any" name={entries[i].id}/></label>)}
      <button className="primary" disabled={busy||!questions.length}>Finish practice</button>
    </form>:<p>Practice window closed.</p>)}
    {attempt&&feedback&&<>
      <strong>{feedback.filter(r=>r.correct).length} of {feedback.length} correct</strong>
      {feedback.map(r=><p key={r.lesson}>{r.correct?'Passed':'Revisit'} · {r.objective} Your answer was {r.answer}. {!r.correct&&r.explanation}</p>)}
      {attempt.challenge?<p>{attempt.decision?'Reviewer response · '+attempt.decision:'Dispute awaiting review'}</p>:<form onSubmit={e=>{
        e.preventDefault();send('challenge',{message:new FormData(e.currentTarget).get('message')})
      }}><label>Dispute a result<input name="message" required maxLength={600}/></label><button disabled={busy}>Request review</button></form>}
    </>}
  </section>
}

type Account={orders:{id:string,course:string,status:string,amount:number}[],turns:{request_id:string,provider:string,lesson:string,status:string,reply:string,tokens:number|null}[]}
export function Receipts({api}:{api:Api}){
  const [data,set]=useState<Account>(),[error,fail]=useState('')
  useEffect(()=>{api('account').then(set).catch(e=>fail(e.message))},[api])
  return <details className="receipts"><summary>Orders and tutor receipts</summary>
    {error&&<p role="alert">{error}</p>}
    {data&&!data.orders.length&&!data.turns.length&&<p>No activity yet.</p>}
    {data?.orders.map(o=><p key={o.id}>{o.course} · {o.amount} test units · {o.status} · {o.id}</p>)}
    {data?.turns.map(t=><details key={t.request_id}>
      <summary>{t.lesson} · {t.provider} · 1 test credit {t.status}</summary>
      <small>{t.request_id} · {t.tokens??'Unknown'} tokens</small><p>{t.reply}</p>
    </details>)}
  </details>
}
