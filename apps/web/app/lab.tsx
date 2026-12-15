'use client'
import {useEffect,useRef,useState} from 'react'

const frameHtml=`<!doctype html><meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline' 'unsafe-eval' blob:; worker-src blob:; connect-src 'none'">
<script>
addEventListener('message',e=>{
  const port=e.ports[0]
  const url=URL.createObjectURL(new Blob([e.data.runtime],{type:'text/javascript'}))
  const worker=new Worker(url)
  function end(data){worker.terminate();URL.revokeObjectURL(url);port.postMessage(data)}
  worker.onmessage=m=>end(m.data)
  worker.onerror=e=>end({error:e.message||'Runtime could not start.'})
  worker.postMessage(e.data.input)
},{once:true})
</script>`
const runner=`
;self.onmessage=async ({data:{kind,x,y,code}})=>{
  try{
    let text=''
    if(kind==='python'){
      const Sk=self.Sk
      Sk.configure({__future__:Sk.python3,execLimit:1200,output:s=>{
        if(text.length+s.length>2000)throw Error('Output limit exceeded')
        text+=s
      },read:path=>{
        const files=Sk.builtinFiles.files
        if(!Object.prototype.hasOwnProperty.call(files,path))throw Error('Module unavailable')
        return files[path]
      }})
      await Sk.misceval.asyncToPromise(()=>Sk.importMainWithBody('main',false,'amounts = ['+x+', '+y+']\\n'+code,true))
    }else{
      const SQL=await initSqlJs()
      const db=new SQL.Database()
      db.run('CREATE TABLE sales(amount INTEGER); INSERT INTO sales VALUES ('+x+'),('+y+')')
      if(!/^select\\s/i.test(code.trim())||code.trim().replace(/;$/,'').includes(';'))throw Error('Use one SELECT statement.')
      const stmt=db.prepare(code)
      let n=0
      while(stmt.step()){
        if(++n>30)throw Error('Limit the result to 30 rows')
        text+=stmt.get().map(v=>v===null?'NULL':String(v)).join(' | ')+'\\n'
        if(text.length>2000)throw Error('Output limit exceeded')
      }
      stmt.free();db.close()
    }
    self.postMessage({text:text.trim()})
  }catch(err){self.postMessage({error:String(err).slice(0,500)})}
}
`

export function starter(kind:string){
  return kind==='python'?'print(amounts[0])':kind==='sql'?'SELECT amount FROM sales;':''
}

type Props={kind:string,x:number,y:number,code:string,change:(s:string)=>void,result:(r:string)=>void}
export default function Lab({kind,x,y,code,change,result}:Props){
  const [output,show]=useState(''),[running,set]=useState(false)
  const stop=useRef<()=>void>(()=>{})
  useEffect(()=>{show('');set(false);return ()=>stop.current()},[x,y,code])
  async function run(){
    const frame=document.createElement('iframe'),channel=new MessageChannel()
    frame.hidden=true
    frame.sandbox.add('allow-scripts')
    const abort=new AbortController()
    const timer=setTimeout(()=>finish('timeout','Time limit reached.'),5000)
    stop.current=()=>{clearTimeout(timer);abort.abort();channel.port1.close();frame.remove()}
    function finish(status:string,text:string){
      if(abort.signal.aborted)return
      stop.current();set(false);result(status);show(text)
    }
    set(true);show('Running…')
    try{
      const response=await fetch('/runtimes/'+kind+'.js',{signal:abort.signal})
      if(!response.ok)throw Error()
      const runtime=await response.text()+'\n'+runner
      if(abort.signal.aborted)return
      channel.port1.onmessage=({data})=>{
        if(typeof data?.text!=='string'){finish('error',String(data?.error||'Lab error').slice(0,500));return}
        const text=data.text.slice(0,2000),pass=/^-?\d+(\.0+)?$/.test(text)&&Number(text)===x+y
        finish(pass?'passed':'mismatch',(text||'No output')+'\n'+(pass?'Passed · total matches both orders.':'Try again · return a single total.'))
      }
      frame.onload=()=>frame.contentWindow?.postMessage({runtime,input:{kind,x,y,code}},'*',[channel.port2])
      frame.srcdoc=frameHtml;document.body.append(frame)
    }catch{finish('error','Runtime unavailable. Try again.')}
  }
  return <div className="lab">
    <h3>{kind==='python'?'Python · amounts = ['+x+', '+y+']':'SQL · sales(amount) rows '+x+', '+y}</h3>
    <small>Fresh browser worker per run · 5 seconds · {kind==='python'?'Skulpt subset, bundled modules only':'SQLite, one SELECT'}. Practice only. Save progress stores your code.</small>
    <label>Lab code<textarea spellCheck={false} maxLength={4000} value={code} onChange={e=>change(e.target.value)}/></label>
    <button className="primary" disabled={running||!code.trim()} onClick={run}>Run code</button>{' '}
    <button onClick={()=>{stop.current();set(false);show('');change(starter(kind))}}>Reset code</button>
    <pre role="status">{output}</pre>
  </div>
}
