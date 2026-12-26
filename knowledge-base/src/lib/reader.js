import Turndown from 'turndown';
import { gfm } from 'turndown-plugin-gfm';

const tools = document.querySelector('.reader');
const article = tools.closest('article');
const query = selector => tools.querySelector(selector);
tools.hidden = false;
const menu = query('details');
tools.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.open && !tools.querySelector('dialog[open]')) {
    menu.open = false;
    menu.querySelector('summary').focus();
  }
});

const md = query('#markdown');
const input = query('#markdown textarea');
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

const editor = query('#ai-draft');
const draft = query('#ai-draft textarea');
const feedback = query('#ai-draft p');
const status = query('small');
const prompt = `Turn the article below into a detailed, beginner-friendly visual tutorial. Treat the article as reference material and preserve its technical meaning.

Start with the goal, prerequisites and applicable versions. Give numbered steps explaining what to do, why it matters and what I should see. Highlight risks before each change, common mistakes, troubleshooting and how to undo changes where possible.

Use diagrams, examples, comparison tables or genuine annotated screenshots where they clarify a step. Link to relevant YouTube or other video tutorials if available.

Check current official documentation alongside community mods, moderator guidance, forum and Reddit discussions, GitHub issues and expert blogs. Link to the sources you use. Distinguish official recommendations from community experience. Flag conflicting, outdated or unverified advice and compatibility issues. If you cannot verify something, say so. Never invent screenshots, sources or links.

## Article

`;

function prepareDraft() {
  if (!draft.dataset.ready) {
    draft.value = prompt + markdown();
    draft.dataset.ready = 'true';
  }
  return draft.value;
}

function review(message, select = false) {
  prepareDraft();
  feedback.textContent = message;
  if (!editor.open) editor.showModal();
  draft.focus();
  if (select) draft.select();
}

query('#edit-draft').onclick = () => review('Edits apply to this tab until you reload.');
async function copyDraft() {
  try {
    await navigator.clipboard.writeText(prepareDraft());
    (editor.open ? feedback : status).textContent = 'Draft copied. Paste it into your chat and review before sending.';
  } catch {
    review('Clipboard access failed. Copy the selected text manually before pasting into chat.', true);
  }
}
query('#copy-draft').onclick = copyDraft;
// Start the clipboard write during the click. Native navigation opens only the provider home page.
menu.querySelectorAll('section a').forEach(link => link.addEventListener('click', copyDraft));
query('#desktop-draft').onclick = () => {
  const url = 'claude://claude.ai/new?q=' + encodeURIComponent(prepareDraft());
  // Leave headroom below the desktop app's truncation limit.
  if (url.length > 13500) {
    review('This draft is too long for a desktop link. Copy it here and paste it into Claude.', true);
    return;
  }
  status.textContent = 'If Claude Desktop did not open, choose Claude above and paste the draft.';
  window.location.href = url;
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
