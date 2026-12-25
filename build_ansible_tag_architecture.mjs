import fs from 'node:fs/promises';
import { readFileSync } from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { Workbook, SpreadsheetFile } from '@oai/artifact-tool';

const root = process.cwd();
const outDir = path.join(root, 'outputs', 'ansible-tag-architecture');
const playbooks = (await fs.readdir(path.join(root, 'playbooks'))).filter(x => x.endsWith('.yml') || x.endsWith('.yaml')).sort();

function parseTasks(playbook) {
  let text = '';
  try {
    text = execFileSync('ansible-playbook', ['-i', 'inventories/production/hosts.yml', `playbooks/${playbook}`, '--list-tasks'], { cwd: root, encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
  } catch (e) { text = `${e.stdout || ''}\n${e.stderr || ''}`; }
  const rows = [];
  for (const line of text.split(/\r?\n/)) {
    const m = line.match(/^\s*([^:]+(?::[^:]+)?)\s+TAGS:\s*\[([^\]]*)\]\s*$/);
    if (!m || /^(playbook|PLAY|play\s)/i.test(m[1].trim())) continue;
    const full = m[1].trim();
    const idx = full.indexOf(' : ');
    const role = idx >= 0 ? full.slice(0, idx).trim() : '';
    const task = idx >= 0 ? full.slice(idx + 3).trim() : full;
    const tags = m[2].split(',').map(x => x.trim()).filter(Boolean);
    rows.push({ playbook, role, task, tags: tags.join(', '), tagCount: tags.length });
  }
  return rows;
}

const taskRows = playbooks.flatMap(parseTasks);
const roleRows = [];
for (const name of (await fs.readdir(path.join(root, 'collections/ansible_collections/nima/platform/roles'))).sort()) {
  const usedBy = playbooks.filter(p => {
    const t = readFileSync(path.join(root, 'playbooks', p), 'utf8');
    return t.includes(`nima.platform.${name}`);
  });
  roleRows.push([name, usedBy.join(', '), usedBy.length ? 'Referenced' : 'Not directly referenced']);
}

const envRows = [];
for (const env of ['lab', 'staging', 'production']) {
  const inv = path.join(root, 'inventories', env);
  const files = [];
  async function walk(d) { for (const e of await fs.readdir(d, { withFileTypes: true })) { const p = path.join(d, e.name); if (e.isDirectory()) await walk(p); else files.push(path.relative(root, p)); } }
  await walk(inv);
  const hosts = files.filter(f => /hosts\.(yml|yaml)$/.test(f)).join(', ');
  const vars = files.filter(f => f.includes('group_vars')).join(', ');
  envRows.push([env, hosts, vars, env === 'production' ? 'Production hosts and stricter access/network policy' : env === 'lab' ? 'Vagrant/lab hosts and lab-specific network policy' : 'Reserved staging inventory; populate before rollout']);
}

const tagMap = new Map();
for (const r of taskRows) for (const tag of r.tags.split(',').map(x => x.trim()).filter(Boolean)) { if (!tagMap.has(tag)) tagMap.set(tag, { count: 0, playbooks: new Set(), roles: new Set(), examples: [] }); const v = tagMap.get(tag); v.count++; v.playbooks.add(r.playbook); if (r.role) v.roles.add(r.role); if (v.examples.length < 3) v.examples.push(r.task); }
const tagRows = [...tagMap.entries()].sort((a,b) => a[0].localeCompare(b[0])).map(([tag,v]) => [tag, v.count, [...v.playbooks].join(', '), [...v.roles].join(', '), v.examples.join(' | ')]);

const wb = Workbook.create({ defaultFont: 'Aptos' });
const sheets = {};
for (const n of ['Overview', 'Playbooks', 'Tasks & Tags', 'Roles', 'Environments', 'Tag Catalog']) sheets[n] = wb.worksheets.add(n);
const header = (sheet, range) => { const r = sheet.getRange(range); r.format.fill = '#1F4E78'; r.format.font = { bold: true, color: '#FFFFFF' }; r.format.horizontalAlignment = 'Center'; r.format.wrapText = true; };
const table = (sheet, start, rows, widths = []) => { if (!rows.length) return; const cols = rows[0].length; const end = String.fromCharCode(64 + cols); sheet.getRange(`${start}:${end}${Number(start.slice(1)) + rows.length - 1}`).values = rows; if (widths.length) widths.forEach((w,i) => { sheet.getRangeByIndexes(0,i,1,1).format.columnWidth = w; }); };
for (const s of Object.values(sheets)) { s.showGridLines = false; s.freezePanes.freezeRows(1); }

sheets['Overview'].getRange('A1:B8').values = [['Ansible Tag Architecture', ''], ['Generated from', root], ['Playbooks discovered', playbooks.length], ['Task rows extracted', taskRows.length], ['Unique tags', tagRows.length], ['Roles discovered', roleRows.length], ['Environments', 'lab, staging, production'], ['Extraction method', 'ansible-playbook --list-tasks against production inventory']];
sheets['Overview'].getRange('A1:B1').format.fill = '#1F4E78'; sheets['Overview'].getRange('A1:B1').format.font = { bold: true, color: '#FFFFFF', size: 14 }; sheets['Overview'].getRange('A1:B8').format.wrapText = true;

const pbRows = [['Playbook', 'Path', 'Purpose / role entry points']].concat(playbooks.map(p => [p, `playbooks/${p}`, taskRows.some(r => r.playbook === p) ? `${taskRows.filter(r => r.playbook === p).length} extracted task rows` : 'No task rows extracted']));
sheets['Playbooks'].getRange(`A1:C${pbRows.length}`).values = pbRows; header(sheets['Playbooks'], 'A1:C1'); sheets['Playbooks'].getRange('A:C').format.columnWidth = 28;
const tr = [['Playbook', 'Role / source', 'Task', 'Tags', 'Tag count']].concat(taskRows.map(r => [r.playbook, r.role, r.task, r.tags, r.tagCount]));
sheets['Tasks & Tags'].getRange(`A1:E${tr.length}`).values = tr; header(sheets['Tasks & Tags'], 'A1:E1'); sheets['Tasks & Tags'].getRange('A:E').format.columnWidth = 34; sheets['Tasks & Tags'].getRange(`C2:D${tr.length}`).format.wrapText = true;
const rr = [['Role', 'Referenced by playbooks', 'Status']].concat(roleRows); sheets['Roles'].getRange(`A1:C${rr.length}`).values = rr; header(sheets['Roles'], 'A1:C1'); sheets['Roles'].getRange('A:C').format.columnWidth = 34;
const er = [['Environment', 'Inventory file', 'Variable directories/files', 'Scope note']].concat(envRows); sheets['Environments'].getRange(`A1:D${er.length}`).values = er; header(sheets['Environments'], 'A1:D1'); sheets['Environments'].getRange('A:D').format.columnWidth = 42; sheets['Environments'].getRange('D:D').format.wrapText = true;
const tg = [['Tag', 'Task count', 'Playbooks', 'Roles', 'Example tasks']].concat(tagRows); sheets['Tag Catalog'].getRange(`A1:E${tg.length}`).values = tg; header(sheets['Tag Catalog'], 'A1:E1'); sheets['Tag Catalog'].getRange('A:E').format.columnWidth = 34; sheets['Tag Catalog'].getRange('E:E').format.wrapText = true;

for (const s of Object.values(sheets)) { const used = s.getUsedRange(); if (used) used.format.verticalAlignment = 'Center'; }
await wb.recalculate();
await fs.mkdir(outDir, { recursive: true });
const xlsx = await SpreadsheetFile.exportXlsx(wb); await xlsx.save(path.join(outDir, 'ansible-tag-architecture.xlsx'));
console.log(JSON.stringify({ output: path.join(outDir, 'ansible-tag-architecture.xlsx'), playbooks: playbooks.length, tasks: taskRows.length, roles: roleRows.length, tags: tagRows.length }));
