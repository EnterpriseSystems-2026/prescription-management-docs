import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { posix } from 'node:path';

const files = new Set(execFileSync('git', ['ls-files', '-z'], {encoding:'utf8'}).split('\0'));
const read = path => readFileSync(path, 'utf8');
const headings = new Map();
let links = 0;
for (const file of files) {
  if (!file.endsWith('.md')) continue;
  const md = read(file).replace(/^```[^]*?^```/gm, '');
  const slugs = new Set();
  for (const [,title] of md.matchAll(/^#+ +(.+)$/gm)) {
    const base = title.trim().toLowerCase().replace(/\[([^\]]+)\]\([^)]+\)/g,'$1')
      .replace(/[^\p{L}\p{N} _-]/gu,'').replaceAll(' ', '-');
    let slug = base;
    for (let i=1; slugs.has(slug); i++) slug = base + '-' + i;
    slugs.add(slug);
  }
  headings.set(file,slugs);
}
for (const file of headings.keys()) {
  for (const [,url] of read(file).matchAll(/\]\(([^)\s]+)\)/g)) {
    if (/^[a-z]+:|^\/\//i.test(url)) continue;
    const [path,anchor] = url.split('#').map(decodeURIComponent);
    const target = path ? posix.join(posix.dirname(file),path).replace(/\/$/,'') : file;
    links++;
    if (!(files.has(target) || [...files].some(p => p.startsWith(target + '/'))) ||
        (anchor && headings.has(target) && !headings.get(target).has(anchor))) {
      console.error(file, url);
      process.exitCode = 1;
    }
  }
}
console.log(links, 'relative links checked in', headings.size, 'Markdown files');
