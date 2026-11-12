#!/usr/bin/env node
// Prove della guardia cloud: node .claude/hooks/guardiano-cloud.test.js  (deve finire con «0 errori»)
const { decidi } = require('./guardiano-cloud.js');
const { spawnSync } = require('child_process');
const path = require('path');

const CASI = [
  // [strumento, input, true = fermato nel cloud]
  ['mcp__7a2a9e5e-b298__send_message', { to: ['x'] }, true],
  ['mcp__7a2a9e5e-b298__reply', { body: 'x' }, true],
  ['mcp__7a2a9e5e-b298__create_draft', { to: 'x' }, true],
  ['mcp__7a2a9e5e-b298__forward', {}, true],
  ['mcp__7a2a9e5e-b298__search_threads', { q: 'x' }, false],
  ['mcp__7a2a9e5e-b298__get_thread', { id: 'x' }, false],
  ['mcp__7a2a9e5e-b298__trash_thread', { id: 'x' }, true],
  ['mcp__Read_and_Send_iMessages__send_imessage', { text: 'x' }, true],
  ['mcp__Read_and_Send_iMessages__read_imessages', {}, false],
  ['mcp__22f9b5b8__graphql_mutation', { query: 'mutation { refundCreate(input:{}) { refund { id } } }' }, true],
  ['mcp__Shopify__graphql_mutation', { query: 'mutation { productUpdate(product:{title:"a"}) {x} }' }, true],
  ['mcp__Shopify__graphql_query', { query: '{ products(first:1){ nodes { id } } }' }, false],
  ['mcp__22f9b5b8__set-inventory', {}, true],
  ['mcp__22f9b5b8__create-discount', {}, true],
  ['mcp__22f9b5b8__bulk-update-product-status', { status: 'ACTIVE' }, true],
  ['mcp__22f9b5b8__get-order', {}, false],
  ['mcp__22f9b5b8__search_products', {}, false],
  ['mcp__d8f4f831__execute_sql', { query: 'delete from workshop.events where id=1' }, true],
  ['mcp__d8f4f831__execute_sql', { query: 'select count(*) from cornici.ordini' }, false],
  ['mcp__d8f4f831__execute_sql', { query: 'update x set a=1' }, false],   // lo ferma il guardiano SQL (chiede)
  ['mcp__845bb870__delete', { path: '/x' }, true],
  ['mcp__845bb870__move', { from_path: '/a', to_path: '/b' }, true],
  ['mcp__845bb870__list_folder', { path: '/x' }, false],
  ['mcp__bff7c571__delete_event', {}, true],
  ['mcp__bff7c571__list_events', {}, false],
  ['mcp__ccd_session_mgmt__send_message', { message: 'ciao' }, false],
  ['mcp__ccd_session__start_session', {}, false],
  ['Bash', { command: 'curl -X POST https://api-v2.fattureincloud.it/c/1/issued_documents -d @f.json' }, true],
  ['Bash', { command: 'curl https://api-v2.fattureincloud.it/c/1/issued_documents' }, false],
  ['Bash', { command: 'shopify theme publish --theme 123' }, true],
  ['Bash', { command: 'shopify theme push --live' }, true],
  ['Bash', { command: 'shopify app deploy' }, true],
  ['Bash', { command: 'shopify theme dev' }, false],
  ['Bash', { command: 'curl -X POST https://inuitbookshop.myshopify.com/admin/api/2025-01/graphql.json -d \'{"query":"mutation { x }"}\'' }, true],
  ['Bash', { command: 'psql "$DB" -c "delete from cornici.ordini"' }, true],
  ['Bash', { command: 'git push origin main' }, false],
  ['Bash', { command: 'npm run build' }, false],
  ['Bash', { command: 'rm -rf node_modules' }, false],
  ['Read', { file_path: '/x' }, false],
  ['Edit', { file_path: '/x', old_string: 'a', new_string: 'b' }, false],
];

let errori = 0;
for (const [t, inp, atteso] of CASI) {
  const r = !!decidi(t, inp);
  if (r !== atteso) { errori++; console.log('ERRORE', t, JSON.stringify(inp), 'atteso', atteso, 'avuto', r); }
}

// Come hook vero: nel cloud rifiuta, sul Mac tace
const js = path.join(__dirname, 'guardiano-cloud.js');
function lancia(luogo, ev, args = []) {
  const r = spawnSync('node', [js, ...args], { input: JSON.stringify(ev), env: { ...process.env, GUARDIA_CLOUD_PROVA: luogo }, encoding: 'utf8' });
  return { out: r.stdout.trim(), code: r.status };
}
const invio = { tool_name: 'mcp__x__send_message', tool_input: { to: 'x' } };
let r = lancia('cloud', invio);
if (r.code !== 0 || !/"permissionDecision":"deny"/.test(r.out) || !/dal cloud no/.test(r.out)) { errori++; console.log('ERRORE hook cloud', r); }
r = lancia('mac', invio);
if (r.code !== 0 || r.out !== '') { errori++; console.log('ERRORE hook mac non tace', r); }
r = lancia('cloud', { tool_name: 'Read', tool_input: {} });
if (r.code !== 0 || r.out !== '') { errori++; console.log('ERRORE hook cloud lettura', r); }
r = lancia('cloud', {}, ['--avvio']);
if (!/gira nel cloud/.test(r.out)) { errori++; console.log('ERRORE avvio cloud', r); }
r = lancia('mac', {}, ['--avvio']);
if (r.out !== '') { errori++; console.log('ERRORE avvio mac non tace', r); }
// Senza GUARDIA_CLOUD_PROVA: su questo computer
const qui = spawnSync('node', [js], { input: JSON.stringify(invio), env: { ...process.env, GUARDIA_CLOUD_PROVA: '' }, encoding: 'utf8' });
const luogo = require('./guardiano-cloud.js').nelCloud() ? 'cloud' : 'Mac';
console.log('Qui siamo:', luogo, '· invio', qui.stdout.trim() ? 'FERMATO' : 'lasciato a regole.py');

console.log((CASI.length + 5) + ' prove, ' + errori + ' errori');
process.exit(errori ? 1 : 0);
