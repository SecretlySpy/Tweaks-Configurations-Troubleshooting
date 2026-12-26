import Turndown from 'turndown';
import { gfm } from 'turndown-plugin-gfm';

const tools = document.querySelector('.reader');
const article = tools.closest('article');
const query = selector => tools.querySelector(selector);
tools.hidden = false;
const menu = query('details');
tools.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.open) {
    menu.open = false;
    menu.querySelector('summary').focus();
  }
});

const md = query('#markdown');
const input = query('textarea');
function markdown() {
  const copy = document.createElement('div');
  for (const el of article.querySelectorAll('h1, .lede, .guide-companion, .reference-article > .companion-copy')) {
    copy.append(el.cloneNode(true));
  }
  copy.querySelectorAll('button,.companion-label').forEach(el => el.remove());
  copy.querySelectorAll('strong, .terminal-sample-head span').forEach(el => el.after(' '));
  copy.querySelectorAll('pre').forEach(pre => {
    const code = document.createElement('code');
    code.textContent = pre.textContent;
    pre.replaceChildren(code);
  });
  const converter = new Turndown({headingStyle:'atx',codeBlockStyle:'fenced'});
  converter.use(gfm);
  return converter.turndown(copy);
}
function preview() {
  input.value = markdown();
  md.showModal();
  input.select();
}
query('#view-md').onclick = preview;
query('#copy-page').onclick = async () => {
  try {
    await navigator.clipboard.writeText(markdown());
    query('small').textContent = 'Reviewed article copied without original transcripts.';
  } catch {
    query('small').textContent = 'Select and copy the Markdown manually.';
    preview();
  }
};

const contents = document.createElement('details');
const summary = document.createElement('summary');
summary.textContent = 'Article sections';
contents.append(summary);
article.querySelectorAll('.companion-copy h2').forEach((heading,index) => {
  heading.id ||= 'article-section-' + index;
  const link = document.createElement('a');
  link.href = '#' + heading.id;
  link.textContent = heading.textContent;
  contents.append(link);
});
if (contents.childElementCount > 1) tools.prepend(contents);

const viewer = query('#viewer');
const frame = query('#viewer div');
const zoom = query('#zoom');
zoom.onclick = () => {
  zoom.textContent = frame.classList.toggle('full') ? 'Fit image' : 'Actual size';
};
article.querySelectorAll('figure img').forEach(img => {
  const figure = img.closest('figure');
  const button = document.createElement('button');
  button.className = 'expand-image';
  button.textContent = 'Enlarge image';
  button.setAttribute('aria-label','Enlarge image — ' + img.alt);
  figure.append(button);
  img.style.cursor = 'zoom-in';
  img.onclick = button.onclick = () => {
    button.focus({preventScroll:true});
    const full = new Image();
    full.src = img.currentSrc || img.src;
    full.alt = img.alt;
    full.style.transform = getComputedStyle(img).transform;
    frame.classList.remove('full');
    zoom.textContent = 'Actual size';
    frame.replaceChildren(full);
    query('#viewer p').textContent = figure.querySelector('figcaption')?.textContent || img.alt;
    query('#viewer a').href = full.src;
    viewer.showModal();
  };
});
