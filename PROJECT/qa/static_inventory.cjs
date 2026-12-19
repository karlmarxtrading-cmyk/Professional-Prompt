// Parse declarations without running modules, loading tsconfig or resolving imports.
const fs = require('node:fs');
const path = require('node:path');
const {createHash}=require('node:crypto');
const ts = require(process.env.REVIEW_TYPESCRIPT || 'typescript');
const root = path.resolve(process.argv[2]);
const list=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));
const hash=b=>createHash('sha256').update(b).digest('hex');
function review({corpus, member, sha256}){
    const file=path.resolve(root,corpus,member);
    if (!file.startsWith(root+path.sep))throw Error('Invalid source');
    const data=fs.readFileSync(file);
    if(hash(data)!==sha256)throw Error(member);
    const content=data.toString('utf8');
    const ast=ts.createSourceFile(file, content, ts.ScriptTarget.Latest, true);
    const spans=[];
    function visit(n){
        if (ts.isMethodDeclaration(n)||ts.isFunctionDeclaration(n)||ts.isVariableDeclaration(n)||
            ts.isClassDeclaration(n)||ts.isInterfaceDeclaration(n)||ts.isPropertyAssignment(n)||
            ts.isArrowFunction(n)||ts.isStringLiteral(n)&&n.text.length>80) {
            const here=ast.getLineAndCharacterOfPosition(n.getStart());
            const text=n.getText(ast);
            const names=[];
            for (let [key,pattern]of [
                ['instruction',/prompt|instruction|brief/i],['feedback',/error|alert|status|aria-live/i],
                ['persistence',/localStorage|sessionStorage/],['event',/listener|onclick|onchange|dispatch/i],
                ['external',/fetch\(|https?:|XMLHttp/i],['validation',/validate|schema|expect\(|assert/i]]) {
                if(pattern.test(text))names.push(key)
            }
            spans.push([ts.SyntaxKind[n.kind],here.line+1,here.character+1,hash(text),names]);
        }
        ts.forEachChild(n,visit);
    }
    visit(ast);
    return {corpus,member,sha256,spans,syntax:ast.parseDiagnostics.map(e=>[e.code,e.start])};
}
const files=list.map(review);
const result={parser:'TypeScript '+ts.version,files:files.length,units:files.reduce((a,r)=>a+r.spans.length,0),entries:files};
fs.writeFileSync(path.resolve(__dirname,'../evidence/revision/syntax.json'),JSON.stringify(result));
console.log(result.files,result.units,files.filter(r=>r.syntax.length).map(r=>[r.member,r.syntax.length]).slice(0,4));
