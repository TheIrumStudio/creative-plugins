// Local, read-only MCP catalog. Only the adjacent bundled JSON file is read.
import { readFileSync } from 'node:fs'
import { createInterface } from 'node:readline'

const catalog = JSON.parse(readFileSync(new URL('./catalog.json', import.meta.url), 'utf8'))
const versions = ['2025-11-25','2025-06-18','2025-03-26','2024-11-05']
const annotations = { readOnlyHint: true, destructiveHint: false, openWorldHint: false }
const tools = [
  {name:'find_creative_skill',description:'Search The Irum Studio’s five local workflows by task or keyword, in English or Korean. Omit query to list them all.',
   inputSchema:{type:'object',properties:{query:{type:'string',maxLength:200}},additionalProperties:false},annotations},
  {name:'get_creative_brief',description:'Get a skill’s local requirements, license link, example prompts, install command and source guide. Does not run the command.',
   inputSchema:{type:'object',properties:{skill:{type:'string',enum:catalog.map(c=>c.skill)}},required:['skill'],additionalProperties:false},annotations}
]
const text = value => ({content:[{type:'text', text:JSON.stringify(value,null,2)}]})
const invalid = () => ({isError:true,content:[{type:'text',text:'Use a listed skill name or a short search query.'}]})
const clean = s=>s.normalize('NFKC').toLowerCase()
function call(name, args) {
  if(!args || Array.isArray(args) || typeof args!=='object')return invalid()
  if(name==='get_creative_brief'){
    const item=catalog.find(c=>c.skill===args.skill)
    return item && Object.keys(args).length===1 ? text(item) : invalid()
  }
  if(name!=='find_creative_skill'||Object.keys(args).some(k=>k!=='query'))return invalid()
  const query=args.query===undefined?'':args.query
  if(typeof query!=='string'||query.length>200)return invalid()
  const words=clean(query).split(/[^\p{L}\p{N}]+/u).filter(Boolean)
  const matches=catalog.map(item=>{
    const {skill,title,description,keywords,ko,example,example_ko,custom,custom_ko,url}=item
    const corpus=clean([skill,title,description,keywords,ko,example,example_ko,custom,custom_ko].join(' '))
    const hits=words.filter(w=>corpus.includes(w)).length
    return {skill,title,description,ko,url,hits}
  }).filter(x=>!words.length||x.hits).sort((a,b)=>b.hits-a.hits)
  return text(matches)
}
function respond(req){
  const id=req?.id??null
  const error=(code,message)=>({jsonrpc:'2.0',id,error:{code,message}})
  if(req?.jsonrpc!=='2.0'||typeof req.method!=='string')return error(-32600,'Invalid request')
  if(req.id===undefined)return
  const params=req.params??{}
  let result
  switch(req.method){
    case 'initialize':
      result={protocolVersion:versions.includes(params.protocolVersion)?params.protocolVersion:versions[0],
        capabilities:{tools:{}},serverInfo:{name:'irum-creative-mcp',version:'1.1.0'}}; break
    case 'ping':result={}; break
    case 'tools/list':result={tools};break
    case 'tools/call':
      if(!tools.some(t=>t.name===params.name))return error(-32602,'Unknown tool')
      result=call(params.name,params.arguments??{});break
    default:return error(-32601,'Unknown method')
  }
  return {jsonrpc:'2.0',id,result}
}
for await(const line of createInterface({input:process.stdin,crlfDelay:Infinity})){
  let reply
  try {reply=respond(JSON.parse(line))} catch {reply={jsonrpc:'2.0',id:null,error:{code:-32700,message:'Parse error'}}}
  if(reply)process.stdout.write(JSON.stringify(reply)+'\n')
}
