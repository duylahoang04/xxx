// Otevře veřejnou stránku FTMO se symboly a jednou za N s opíše zobrazený bid, ask a spread. node zapis.js <výstup.csv> <odečtů> <krok_s>
const {chromium}=require('playwright'),fs=require('fs');const [,,out,n,kr]=process.argv;(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1400,height:2500}});
const otevri=async()=>{await p.goto('https://ftmo.com/en/symbols/',{waitUntil:'domcontentloaded',timeout:60000});await p.waitForTimeout(8000);try{await p.getByText('Continue',{exact:true}).first().click({timeout:3000})}catch(e){}};
await otevri();if(!fs.existsSync(out))fs.writeFileSync(out,'cas,symbol,bid,ask,spread\n');
for(let i=0;i<+n;i++){try{if(i&&i%60==0)await otevri();for(const z of ['Commodities','Indices']){await p.getByText(z,{exact:true}).first().click({timeout:5000});await p.waitForTimeout(4000);
const L=(await p.evaluate(()=>document.body.innerText)).split('\n').map(s=>s.trim());const a=L.indexOf('Symbol'),q=L.indexOf('Bid Price'),r=L.indexOf('Ask Price'),s=L.indexOf('Spread'),k=q-a-1;const T=new Date().toISOString();
for(let j=1;j<=k;j++)fs.appendFileSync(out,[T,L[a+j],L[q+j],L[r+j],L[s+j]].map(x=>String(x).replace(/,/g,'')).join(',')+'\n');}}catch(e){fs.appendFileSync(out,'#'+e.message.slice(0,80).replace(/\n/g,' ')+'\n');try{await otevri()}catch(_){}}
await p.waitForTimeout(+kr*1000);}await b.close();})();
