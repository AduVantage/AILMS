const fs = require('node:fs')
const out = 'public/runtimes/'
fs.mkdirSync(out, {recursive:true})
for (const [file, source] of Object.entries({
  'python.js':'skulpt/dist/skulpt.min.js',
  'sql.js':'sql.js/dist/sql-asm.js'
})) fs.copyFileSync('node_modules/'+source,out+file)
fs.appendFileSync(out+'python.js','\n;'+fs.readFileSync('node_modules/skulpt/dist/skulpt-stdlib.js','utf8'))
for (const pkg of ['skulpt','sql.js']) {
  const dir='node_modules/'+pkg+'/'
  for(const name of fs.readdirSync(dir).filter(f=>/^(LICENSE|COPYING|NOTICE)/i.test(f))){
    if(fs.statSync(dir+name).isFile())fs.copyFileSync(dir+name,out+pkg+'-'+name+'.txt')
  }
}
