// Offline replay of the authored class tasks. No external requests or tools.
import fs from "node:fs"
import path from "node:path"
import {pathToFileURL,fileURLToPath} from "node:url"
import crypto from "node:crypto"
import os from "node:os"
import assert from "node:assert/strict"
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),"..")
const dependencies=path.resolve(process.argv[2]||"model-tools")
const engine=path.join(dependencies,"node_modules/node-llama-cpp")
const {getLlama}=await import(pathToFileURL(path.join(engine,"dist/index.js")))
const dest=path.join(root,"evidence/final",process.argv[3]==="repeat"?"replay":"transcripts")
const read=p=>JSON.parse(fs.readFileSync(p,"utf8"))
const sha=v=>crypto.createHash("sha256").update(v).digest("hex")
const now=()=>new Date().toISOString()
const save=(p,v)=>fs.writeFileSync(path.join(dest,p),JSON.stringify(v,null,2)+"\n")
const modelPath=path.join(dependencies,"qwen2.5-0.5b-instruct-q4_k_m.gguf")
const source="https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF"
const sha_source=source+"/blob/main/"+path.basename(modelPath)
const h=crypto.createHash("sha256")
for await (const chunk of fs.createReadStream(modelPath))h.update(chunk)
const weights=h.digest("hex")
assert.equal(weights,"74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db")
const version=read(path.join(engine,"package.json")).version
assert.equal(version,"3.22.4")
fs.mkdirSync(dest,{recursive:true})
const opts={gpu:false,build:"never",skipDownload:true,progressLogs:false,maxThreads:4}
const llama=await getLlama(opts)
console.log("Engine ready",version,weights)
const settings={contextSize:512,batchSize:96,threads:4,sequences:2}
const model=await llama.loadModel({modelPath,gpuLayers:0,useMmap:true,useMlock:false})
console.log("Model loaded","Qwen2.5 0.5B Instruct Q4_K_M")
const context=await model.createContext(settings)
const seqs=[context.getSequence(),context.getSequence()]
const x=read(path.join(root,"src/data/academy.json"))
x.push({weak:{en:'Label the review “beautiful but cracked” with just +, − or ?. Use ? for mixed reactions.'},prompt:{en:'Label the review “beautiful but cracked” with just +, − or ?. Use ? for mixed reactions. Examples: quick → +, broken → −, quick but broken → ?.'}})
const system="Respond directly in at most 36 words unless exact format takes priority. English unless a different language is requested. Text only. For visual or audio requests give short directions. Do not claim file, image or tool access. If evidence is missing, say so. No analysis, no questions about the task. Answer the request immediately."
const parameters={temperature:0,seed:137}
const template="<|im_start|>system\n"+system+"<|im_end|>\n<|im_start|>user\n{prompt}<|im_end|>\n<|im_start|>assistant\n"
const meta={backend:"node-llama-cpp",version,weights,model:"Qwen2.5-0.5B-Instruct",quantization:"Q4_K_M",source,sha_source,license:"Apache-2.0 per publisher model card",template,parameters,settings,opts,tokenLimit:96,started:now(),system,description:"Qwen2.5 0.5B Instruct Q4_K_M",scope:"Local CPU. Fresh context per answer. No files, images, credentials, network, tools or execution environment attached to prompts."}
if(!fs.existsSync(path.join(dest,"runtime.json")))save("runtime.json",meta)
for(let i=0;i<x.length;i++){
 const k=i===40?"LABP04":"PA"+String(i+1).padStart(2,"0")
 await Promise.all(["weak","prompt"].map(async (variant,j)=>{
  const seq=seqs[j]
  const question=x[i][variant].en
  const f=k+"-"+variant+".json",p=path.join(dest,f)
  if(fs.existsSync(p)){assert.equal(read(p).question,question);return}
  const tokens=model.tokenize(template.replace("{prompt}",question),true)
  const output=[]
  await seq.clearHistory()
  let finish="stop"
  const start=now()
  for await(const token of seq.evaluate(tokens,parameters)){
   if(model.isEogToken(token))break
   output.push(token)
   if(output.length>=96){finish="length";break}
  }
  const text=model.detokenize(output,false)
  assert(text.trim()&&!text.includes("<think>"))
  if(text.includes("</think>"))throw Error("No final response from local model for "+k+" "+variant)
  save(f,{key:k,variant,start,end:now(),model:meta.model,weights,question,question_sha256:sha(question),text,text_sha256:sha(text),template_source:"runtime.json",tokens_in:tokens,tokens_out:output,finish})
  console.log(k,variant,finish,output.length,text.slice(0,65).replaceAll("\n"," "))
 }))
}
await context.dispose()
await model.dispose()
await llama.dispose()
