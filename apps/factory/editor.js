'use strict'
const $=s=>document.querySelector(s), panel=$('#editor'),side=$('aside')
let token='',session,record,dirty=false,selected=0
function node(parent,tag,text,cls){
  const n=document.createElement(tag)
  if(text!==undefined)n.textContent=text
  if(cls)n.className=cls
  parent.append(n)
  return n
}
function notice(s){$('#notice').textContent=s}
async function run(action){
  notice('')
  try{await action()}catch(e){notice(e.message)}
}
function button(p,text,action,cls){
  const b=node(p,'button',text,cls)
  b.onclick=()=>run(async()=>{b.disabled=true;try{await action()}finally{b.disabled=false}})
  return b
}
async function api(path,method='GET',body){
  const r=await fetch('/'+path,{method,headers:{Authorization:'Bearer '+token,'Content-Type':'application/json'},body:JSON.stringify(body)})
  const result=await r.json()
  if(!r.ok)throw Error(Array.isArray(result.detail)?result.detail.map(e=>e.loc.join('.')+' '+e.msg).join(' / '):result.detail)
  return result
}
function field(p,obj,key,label,long=false){
  const wrap=node(p,'label',label),input=node(wrap,long?'textarea':'input')
  input.value=obj[key]??''
  if(typeof obj[key]==='number'){input.type='number';input.step='any'}
  input.oninput=()=>{obj[key]=input.type==='number'?input.valueAsNumber:input.value;dirty=true}
  return input
}
function clean(){
  if(dirty)throw Error('Save your edits or reopen the course before continuing.')
}
async function dashboard(){
  session=await api('courses')
  $('#login').hidden=true
  $('#role').textContent=session.role.toUpperCase()+'  '
  button($('#role'),'Sign out',()=>location.reload(),'light')
  side.hidden=false
  side.replaceChildren()
  node(side,'small',session.courses.length+' COURSES')
  for(const c of session.courses){
    button(side,c.title,async()=>{
      if(dirty&&!confirm('Discard unsaved changes?'))return
      record=await api('courses/'+c.course);dirty=false;selected=0;render()
    },record?.draft.course.id===c.course?'':'light')
    node(side,'small',c.state+' · v'+c.revision)
  }
  if(!record){panel.hidden=false;node(panel,'h1','Course library');node(panel,'p','Open a course to inspect its lessons, review sources or create a new course from its structure.')}
}
$('form').onsubmit=e=>{e.preventDefault();token=$('input').value;$('input').value='';run(dashboard)}
async function refresh(data){
  record=data;dirty=false;render();await dashboard()
}
function render(){
  panel.replaceChildren()
  const d=record.draft,c=d.course,h=record.history[0],role=session.role
  const edit=role==='author'&&!['review','approved'].includes(h.state)
  node(panel,'small',h.state.toUpperCase()+'   /   VERSION '+c.revision+'   /   '+d.lessons.length+' LESSONS')
  node(panel,'h1',c.title)
  const form=node(panel,'fieldset');form.disabled=!edit
  field(form,c,'title','Course title')
  field(form,c,'description','Course description',true)
  field(form,c,'track','Track')
  field(form,c,'prerequisite','Prerequisite')
  for(const m of c.modules)field(form,m,'title','Module title')
  node(form,'h2','Lesson editor')
  const picker=node(panel,'select');picker.setAttribute('aria-label','Choose lesson')
  d.lessons.forEach((l,i)=>node(picker,'option',(i+1)+'. '+l.title))
  picker.selectedIndex=selected
  picker.onchange=()=>{selected=picker.selectedIndex;render()}
  const box=node(panel,'fieldset');box.disabled=!edit
  const l=d.lessons[selected]
  for(const [key,label] of Object.entries({title:'Lesson title',goal:'Objective',body:'Explanation',formula:'Formula',instruction:'Lab instructions'}))
    field(box,l,key,label,['body','instruction'].includes(key))
  node(box,'small','Activity · '+l.activity.kind)
  for(const ctrl of l.activity.controls)field(box,ctrl,'initial',ctrl.label+' · initial value')
  field(box,l.check,'question','Practice question',true)
  field(box,l.check,'unit','Unit')
  field(box,l.check,'hint','Prepared hint')
  field(box,l.private,'answer','Private answer')
  if(edit&&session.model)button(box,'Suggest revision · '+session.model,async()=>{
    clean()
    const proposal=await api('suggest/'+c.id+'/'+h.id+'/'+selected,'POST')
    if(confirm(JSON.stringify(proposal,null,2)+'\nApply as unsaved changes?')){Object.assign(l,proposal);dirty=true;render()}
  })
  node(box,'h2','Source collection')
  for(const s of d.resources.sources.filter(s=>s.lessons.includes(l.id))){
    node(box,'small',s.rights+' · '+s.lessons.join(', '))
    field(box,s,'title','Source title')
    field(box,s,'reference','Reference or permission record')
    if(s.rights!=='link-only'){
      const area=field(box,s,'extract','Approved extract',true)
      const file=node(node(box,'label','Import plain text'),'input');file.type='file';file.accept='.txt,.md'
      file.onchange=()=>run(async()=>{
        const f=file.files[0];if(!f)return
        if(f.size>16000)throw Error('Choose a short extract of at most 4,000 characters.')
        const value=await f.text()
        if(value.length>4000)throw Error('Extract exceeds 4,000 characters.')
        area.value=value;area.oninput()
      })
    }
    node(box,'hr')
  }
  if(edit){
    for(const rights of ['original','licensed','public-domain','link-only'])button(box,'Add '+rights,()=>{
      d.resources.sources.push({title:'',rights,lessons:[l.id]});dirty=true;render()
    },'light')
    button(panel,'Save draft',async()=>{
      for(const item of d.lessons)item.private.sources=d.resources.sources.filter(s=>s.lessons.includes(item.id)&&s.rights!=='link-only').map(({title,rights})=>({title,rights}))
      await refresh(await api('draft/'+h.id,'PUT',d));notice('Draft saved. Source coverage validated.')
    })
    button(panel,'Create from template',()=>{
      clean()
      const id=prompt('New course ID using lowercase letters, numbers and hyphens')
      if(!id||!(/^[a-z][a-z0-9-]{0,48}$/).test(id))return
      const ids=new Map(d.lessons.map((lesson,i)=>[lesson.id,id+'-'+(i+1)]))
      for(const entry of c.modules.flatMap(m=>m.lessons))entry.id=ids.get(entry.id)
      for(const item of d.lessons)item.id=ids.get(item.id)
      for(const s of d.resources.sources)s.lessons=s.lessons.map(a=>ids.get(a))
      c.id=d.resources.course=id;c.title='New course';c.revision=1
      record.history=[{id:0,state:'new',role:'author',note:'Replace template lessons and verify rights.'}]
      dirty=true;render()
    },'light')
    const advanced=node(panel,'details');node(advanced,'summary','Advanced · edit module order, lessons and source mapping')
    const raw=node(advanced,'textarea');raw.id='raw'
    advanced.ontoggle=()=>{if(advanced.open)raw.value=JSON.stringify(d,null,2)}
    button(advanced,'Validate and save JSON',async()=>refresh(await api('draft/'+h.id,'PUT',JSON.parse(raw.value))))
  }
  const actions={'author-draft':['submit'],'reviewer-review':['approve','return'],'publisher-approved':['publish','return']}[role+'-'+h.state]
  if(actions){
    node(panel,'h2','Review decision')
    node(panel,'p','Check every lesson, verify permissions and reproduce each practice answer before approval.')
    const note=node(node(panel,'label','Decision note'),'textarea')
    for(const action of actions)button(panel,action[0].toUpperCase()+action.slice(1),async()=>{
      clean();await refresh(await api('decision/'+c.id+'/'+h.id+'/'+action,'POST',{note:note.value}))
    })
  }
  node(panel,'h2','Revision history')
  for(const ev of record.history){
    node(panel,'p',[ev.created,ev.role,ev.state,ev.note,ev.hash?.slice(0,12)].join(' · '))
    if(ev.downloadable&&role==='publisher')button(panel,'Download release '+ev.id,async()=>{
      const response=await fetch('/package/'+ev.id,{headers:{Authorization:'Bearer '+token}})
      if(!response.ok)throw Error('Release unavailable.')
      const a=document.createElement('a')
      a.href=URL.createObjectURL(await response.blob())
      a.download=c.id+'-'+ev.id+'.academy.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)
    })
  }
}
