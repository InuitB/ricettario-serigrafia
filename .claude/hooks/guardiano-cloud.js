#!/usr/bin/env node
// Guardia per le chat nel cloud (13/11/2026, intervento 6 della squadra di agenti).
// Copia madre: Dropbox «INUIT 26/Claude/condivisi/strumenti/kit-repo/». Le copie nei repo devono essere uguali.
//
// Sul Mac c'è regole.py (in Dropbox): blocca o chiede il sì di Marco su invii, soldi, pubblicazioni, cancellazioni.
// Nel cloud (chat aperta da claude.ai o dall'iPhone senza Mac) regole.py NON c'è: questa guardia rifiuta
// («deny») quelle azioni con la frase «dal cloud no: fallo da una chat sul Mac».
// Sul Mac non fa NIENTE (esce subito senza dire nulla): lì decide regole.py.
//
// Due usi:
//   node guardiano-cloud.js           -> hook PreToolUse (legge l'azione da stdin)
//   node guardiano-cloud.js --avvio   -> hook SessionStart: nel cloud scrive l'avviso in cima alla chat
// Prova: node .claude/hooks/guardiano-cloud.test.js
// GUARDIA_CLOUD_PROVA=cloud | mac  -> forza il luogo (solo per le prove)

const fs = require('fs');
const os = require('os');
const path = require('path');

const REGOLE = path.join(os.homedir(), 'Dropbox', 'INUIT 26', 'Claude', 'condivisi', 'strumenti', 'regole.py');

function nelCloud() {
  const prova = process.env.GUARDIA_CLOUD_PROVA;
  if (prova === 'cloud') return true;
  if (prova === 'mac') return false;
  if (process.env.CLAUDE_CODE_REMOTE === 'true') return true;  // variabile delle chat nel cloud
  try { return !fs.existsSync(REGOLE); } catch (e) { return true; }
}

const FRASE = 'dal cloud no: fallo da una chat sul Mac';

// ---------------------------------------------------------------- cosa si ferma
const INVII = new Set(['send_message', 'reply', 'forward', 'send_draft', 'create_draft', 'update_draft',
  'send_imessage', 'share_file', 'create_shared_link', 'sign_send_signature_request_reminders',
  'create_notification']);
const CANCELLA = new Set(['trash_message', 'trash_thread', 'delete_draft', 'delete_label', 'trash_file',
  'delete_event', 'delete', 'move', 'mark_message_spam', 'mark_thread_spam']);
// Shopify: tutto ciò che scrive (le letture passano)
const SHOPIFY_SCRIVE = new Set(['graphql_mutation', 'set-inventory', 'create-discount', 'create-product',
  'update-product', 'bulk-update-product-status', 'create-collection', 'update-collection', 'add-to-collection',
  'upload_file', 'create-digital-product', 'create-digital-product-from-link', 'publish-digital-product',
  'upload-digital-product-file', 'upload-digital-product-media', 'import-mock-shop-catalog']);
const SOLDI_SHOPIFY = /refundCreate|returnRefund|orderCancel|orderEditCommit|giftCardCreate|discount\w*Create|discountCode\w*|priceRuleCreate|draftOrderComplete|orderMarkAsPaid|orderCapture|transactionVoid/i;
const CANCELLA_SQL = /\b(delete\s+from|drop\s+(table|schema|function|view)|truncate)\b/i;

function corto(tool) { return String(tool || '').split('__').pop(); }

function decidi(tool, input) {
  tool = String(tool || '');
  input = input || {};
  if (tool.startsWith('mcp__ccd_')) return null;           // messaggi tra chat dell'app: mai toccati
  const c = corto(tool);
  if (tool.startsWith('mcp__')) {
    const testo = JSON.stringify(input);
    if (INVII.has(c)) return 'INVIARE (mail, messaggi, condivisioni) non si fa da una chat nel cloud: lì mancano le regole di Marco sulle mail';
    if (CANCELLA.has(c)) return 'CANCELLARE o spostare (mail, file, eventi) non si fa da una chat nel cloud';
    if (SHOPIFY_SCRIVE.has(c)) {
      if (SOLDI_SHOPIFY.test(testo) || c === 'create-discount') return 'SOLDI su Shopify (rimborsi, sconti, buoni, annullamenti) non si toccano da una chat nel cloud';
      return 'SCRIVERE su Shopify (prodotti, copie, prezzi, pubblicazioni) non si fa da una chat nel cloud';
    }
    if (c === 'execute_sql' && CANCELLA_SQL.test(String(input.query || ''))) return 'CANCELLARE righe o tabelle del database non si fa da una chat nel cloud';
    return null;
  }
  if (tool === 'Bash') {
    const cmd = String(input.command || '');
    if (/fattureincloud|\/api\/fic\//i.test(cmd) && /-X\s*(POST|PUT|PATCH|DELETE)|--request\s+(POST|PUT|PATCH|DELETE)|\s-d\s|--data/i.test(cmd))
      return 'SOLDI: Fatture in Cloud non si tocca da una chat nel cloud';
    if (/myshopify\.com|shopify\.com\/admin/i.test(cmd) && /mutation/i.test(cmd))
      return 'SCRIVERE su Shopify non si fa da una chat nel cloud';
    if (/shopify\s+(theme\s+(publish|push|delete)|app\s+(deploy|release))/i.test(cmd))
      return 'PUBBLICARE su Shopify (tema o app) non si fa da una chat nel cloud';
    if (/\b(psql|supabase)\b/.test(cmd) && CANCELLA_SQL.test(cmd))
      return 'CANCELLARE righe o tabelle del database non si fa da una chat nel cloud';
    if (/api\.resend\.com|api\.sendgrid|smtp|sendmail|gmail\.googleapis\.com\/.*send/i.test(cmd) && /curl|fetch|node|python/i.test(cmd))
      return 'INVIARE mail non si fa da una chat nel cloud';
    return null;
  }
  return null;
}

function avvio() {
  if (!nelCloud()) return;
  process.stdout.write(
    '⚠️ Questa chat gira nel cloud: le regole di Marco qui non ci sono (regole.py, stile delle mail, stampa, ' +
    'conferme). Inviare, soldi, pubblicare, cancellare e scrivere su Shopify sono bloccati («' + FRASE + '»). ' +
    'Dillo a Marco in una riga nella prima risposta: «Questa chat gira nel cloud: le regole di Marco qui non ci sono».\n');
}

function main() {
  if (process.argv.includes('--avvio')) return avvio();
  if (!nelCloud()) return;                                    // sul Mac: decide regole.py
  let dati = '';
  process.stdin.on('data', d => { dati += d; });
  process.stdin.on('end', () => {
    let ev = {};
    try { ev = JSON.parse(dati || '{}'); } catch (e) { return; }
    const perche = decidi(ev.tool_name, ev.tool_input);
    if (!perche) return;
    process.stdout.write(JSON.stringify({
      hookSpecificOutput: {
        hookEventName: 'PreToolUse',
        permissionDecision: 'deny',
        permissionDecisionReason: perche + ' — ' + FRASE + '. Spiega a Marco in parole semplici cosa volevi fare e che va fatto da una chat sul Mac.',
      },
    }));
  });
}

module.exports = { decidi, nelCloud };
if (require.main === module) main();
