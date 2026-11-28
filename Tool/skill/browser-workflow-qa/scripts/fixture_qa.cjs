#!/usr/bin/env node
// Local in-memory fixture only. No automatic installation or network navigation.
'use strict';
(async () => {
  let browser;
  try {
    let playwright;
    try {
      playwright = require(require.resolve('playwright', { paths: [process.cwd(), __dirname] }));
    } catch {
      console.log(JSON.stringify({status:'DEGRADED', reason:'existing playwright module not found'}));
      process.exitCode=3; return;
    }
    try { browser=await playwright.chromium.launch({headless:true}); }
    catch (error) {
      console.log(JSON.stringify({status:'DEGRADED', reason:'existing browser failed to launch', detail:error.message}));
      process.exitCode=3; return;
    }
    const context=await browser.newContext({viewport:{width:800,height:600}});
    await context.route('**/*',route=>route.abort());
    const page=await context.newPage();
    page.setDefaultTimeout(5000);
    await page.setContent('<label>Name <input id="name"></label><button id="save">Save fixture</button><output id="result" role="status"></output>');
    await page.evaluate(()=>document.getElementById('save').addEventListener('click',()=>{
      document.getElementById('result').textContent='Saved '+document.getElementById('name').value;
    }));
    await page.getByRole('textbox',{name:'Name'}).fill('Synthetic');
    await page.getByRole('button',{name:'Save fixture'}).click();
    await page.getByRole('status').filter({hasText:'Saved Synthetic'}).waitFor();
    console.log(JSON.stringify({status:'PASS', cases:1, fixture:'in-memory; all network blocked'}));
  } catch(error) {
    console.error(JSON.stringify({status:'FAIL',reason:error.message}));process.exitCode=1;
  } finally {
    if(browser) await browser.close();
  }
})();
