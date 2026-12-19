import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {chromium} from 'playwright';
const old='https://nickcaplan.github.io/colourstrings-portal-guide/';
const portal='https://colourstrings-portal.pages.dev/guide/';
const root=new URL('../',import.meta.url);
const paths=['','index.html','getting-started.html','office-finance.html?check=guide#family-balances','teacher-register.html'];
const browser=await chromium.launch();
try {
  for(const enabled of [true,false]){
    const ctx=await browser.newContext({javaScriptEnabled:enabled,viewport:{width:390,height:744}});
    await ctx.route('**/*',async route=>{
      const u=new URL(route.request().url());
      if(route.request().method()!=='GET')return route.abort();
      if(u.href.startsWith(portal))return route.fulfill({status:200,contentType:'text/html',body:'<h1>Same-origin Portal guide</h1>'});
      if(!u.href.startsWith(old))return route.abort();
      const asset=u.pathname.slice(new URL(old).pathname.length)||'index.html';
      if(!/^(?:[a-z0-9-]+\.html|assets\/guide-moved\.js)$/.test(asset))return route.fulfill({status:404});
      return route.fulfill({status:200,body:await readFile(new URL(asset,root)),contentType:asset.endsWith('.js')?'application/javascript':'text/html'});
    });
    for(const relative of paths){
      const p=await ctx.newPage();
      const original=new URL(relative,old);
      const slug=original.pathname.split('/').at(-1).replace(/\.html$/,'');
      const next=new URL(slug==='index'?'':slug,portal);
      if(enabled){next.search=original.search;next.hash=original.hash;}
      await p.goto(original.href);await p.waitForURL(next.href,{timeout:6000});
      assert.equal(p.url(),next.href);
      await p.getByRole('heading',{name:'Same-origin Portal guide'}).waitFor();
      await p.close();
    }
    await ctx.close();
  }
} finally {await browser.close();}
console.log('Legacy root and deep pages reach their matching Guide, including query and fragment with JS and chapter fallback without JS.');
