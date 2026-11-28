// Explicit Playwright CLI run-code fixture against a disposable Pi Web preview.
// All mutating requests are intercepted in the browser; nothing is installed/updated.
async (page) => {
  await page.unroute('**/api/plugins');
  await page.unroute('**/api/plugins/check');
  const inventory = page.waitForResponse((response) => response.request().method() === 'GET' &&
    new URL(response.url()).pathname === '/api/plugins');
  await page.getByRole('button', { name: '刷新', exact: true }).click();
  const response = await inventory;
  if (!response.ok()) throw new Error('Plugin inventory unavailable');
  const original = await response.json();
  const calls = [];
  await page.route('**/api/plugins', async (route) => {
    if (route.request().method() !== 'POST') return route.continue();
    calls.push(route.request().postDataJSON());
    await route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(original) });
  });
  await page.route('**/api/plugins/check', async (route) => {
    const request = route.request().postDataJSON();
    calls.push({ action: 'check', ...request });
    await route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ updates: [
      { source: request.source, scope: request.scope, displayName: 'rpiv-todo', state: 'update-available', latestVersion: '99.0.0' },
    ] }) });
  });
  const todo = page.getByRole('button', { name: 'rpiv-todo', exact: true });
  await todo.click();
  if (!(await todo.getAttribute('title')).startsWith('npm:@juicesharp/rpiv-todo')) throw new Error('Full source missing from tooltip');
  await page.getByRole('button', { name: '检查', exact: true }).click();
  await page.getByRole('button', { name: '更新', exact: true }).click();
  await page.getByText('包已更新。', { exact: true }).waitFor();
  await page.getByRole('button', { name: '添加插件', exact: true }).click();
  await page.locator('#plugin-source').fill('npm:@example/source-proof');
  const installation = page.waitForResponse((result) => result.request().method() === 'POST' &&
    new URL(result.url()).pathname === '/api/plugins');
  await page.getByRole('button', { name: '安装', exact: true }).click();
  await installation;
  const check = calls.find((item) => item.action === 'check');
  const update = calls.find((item) => item.action === 'update');
  const install = calls.find((item) => item.action === 'install');
  if (check?.source !== 'npm:@juicesharp/rpiv-todo' || update?.source !== check.source ||
      install?.source !== 'npm:@example/source-proof') throw new Error('Display labels leaked into package identity');
  return { mockOnly: true, originalPackages: original.packages.length,
    requests: calls.map(({ action, source, scope }) => ({ action, source, scope })) };
}
