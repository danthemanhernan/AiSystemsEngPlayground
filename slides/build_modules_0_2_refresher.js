const pptxgen = require('pptxgenjs');

const pptx = new pptxgen();
pptx.layout = 'LAYOUT_WIDE';
pptx.author = 'AI Systems Engineering Course';
pptx.subject = 'Modules 0–2 and Lab 1 refresher';
pptx.title = 'AI Systems Engineering: Modules 0–2 + Lab 1';
pptx.company = 'AI Systems Engineering Course';
pptx.lang = 'en-US';
pptx.theme = { headFontFace: 'Aptos Display', bodyFontFace: 'Aptos', lang: 'en-US' };

const C = { bg: '0B1020', panel: '131D35', panel2: '1B2947', ink: 'F5F7FB', muted: 'B9C3D5', cyan: '86E1FF', green: 'B6F09C', gold: 'FFD166', red: 'FF7B7B', line: '49617F' };
const S = pptx.ShapeType;
function bg(slide) { slide.background = { color: C.bg }; }
function header(slide, kicker, title, sub) {
  slide.addText(kicker.toUpperCase(), { x: 0.68, y: 0.28, w: 4.5, h: 0.22, fontSize: 10, bold: true, color: C.cyan, margin: 0, charSpacing: 1.5 });
  slide.addText(title, { x: 0.68, y: 0.58, w: 12, h: 0.55, fontSize: 30, bold: true, color: C.ink, margin: 0, fit: 'shrink' });
  if (sub) slide.addText(sub, { x: 0.7, y: 1.18, w: 11.7, h: 0.32, fontSize: 14, color: C.muted, margin: 0, fit: 'shrink' });
}
function box(slide, text, x, y, w, h, fill=C.panel, color=C.ink, size=15) {
  slide.addShape(S.roundRect, { x, y, w, h, rectRadius: 0.08, fill: { color: fill }, line: { color: C.line, pt: 1 } });
  slide.addText(text, { x: x + 0.08, y: y + 0.08, w: w - 0.16, h: h - 0.16, fontSize: size, color, bold: true, align: 'center', valign: 'mid', margin: 0.03, fit: 'shrink' });
}
function arrow(slide, x1, y1, x2, y2, color=C.cyan) { slide.addShape(S.line, { x: x1, y: y1, w: x2-x1, h: y2-y1, line: { color, pt: 1.7, endArrowType: 'triangle' } }); }
function note(slide, urls) { slide.addNotes([`[Sources]\n${urls.join('\n')}`]); }
function footer(slide, n) { slide.addText(`${n}  |  AI Systems Engineering`, { x: 0.7, y: 7.12, w: 12, h: 0.16, fontSize: 9, color: '71809A', margin: 0, align: 'right' }); }
function bullets(slide, items, x, y, w, h, size=17, color=C.ink) {
  const runs = [];
  items.forEach((t, i) => { runs.push({ text: t, options: { bullet: { type: 'bullet' }, breakLine: i < items.length - 1 } }); });
  slide.addText(runs, { x, y, w, h, fontSize: size, color, margin: 0.02, breakLine: false, fit: 'shrink', paraSpaceAfterPt: 12, valign: 'top' });
}

let n = 1;
let s = pptx.addSlide(); bg(s);
s.addText('AI Systems Engineering', { x: 0.8, y: 2.05, w: 11.8, h: 0.7, fontSize: 42, bold: true, color: C.ink, align: 'center', margin: 0 });
s.addText('Modules 0–2 + Lab 1 refresher', { x: 1.5, y: 2.9, w: 10.3, h: 0.45, fontSize: 24, color: C.cyan, align: 'center', margin: 0 });
s.addText('Trace one factory-assistant request from system boundary to next-token choice.', { x: 1.65, y: 3.75, w: 10, h: 0.35, fontSize: 17, color: C.muted, align: 'center', margin: 0 });
s.addText('LEARN BY DRAWING → RUNNING → EXPLAINING', { x: 3.65, y: 4.55, w: 6.1, h: 0.25, fontSize: 11, bold: true, color: C.gold, align: 'center', margin: 0, charSpacing: 1.3 }); footer(s, n++);
note(s, ['Local course modules: modules/00_foundations.md, modules/01_transformer_internals.md, modules/02_tokenization_generation.md']);

s = pptx.addSlide(); bg(s); header(s, '01 / Module 0', 'Start with the system boundary', 'The model is one component inside a larger control loop.');
// connectors first
arrow(s, 2.05, 2.35, 2.55, 2.35); arrow(s, 4.05, 2.35, 4.55, 2.35); arrow(s, 6.05, 2.35, 6.55, 2.35); arrow(s, 8.1, 2.35, 8.6, 2.35); arrow(s, 10.2, 2.35, 10.7, 2.35);
box(s, 'Operator\n/ app', 0.75, 1.85, 1.3, 1.0); box(s, 'Orchestrator\nplans + tools', 2.6, 1.85, 1.5, 1.0); box(s, 'Router\npolicy', 4.6, 1.85, 1.45, 1.0); box(s, 'Inference\nengine', 6.6, 1.85, 1.5, 1.0); box(s, 'GPU\ncompute + HBM', 8.65, 1.85, 1.55, 1.0); box(s, 'Answer\n+ telemetry', 10.75, 1.85, 1.55, 1.0);
  box(s, 'Tools: historian • alarms • manuals', 3.4, 3.65, 5.2, 0.7, C.panel2, C.gold, 17); arrow(s, 5.95, 3.6, 5.95, 2.95, C.gold);
  bullets(s, ['Latency = time for one request', 'Throughput = requests or tokens per second', 'Keep orchestration deterministic; contain model uncertainty'], 1.05, 5.0, 10.8, 1.2, 18); footer(s, n++);
note(s, ['Local course module: modules/00_foundations.md']);

s = pptx.addSlide(); bg(s); header(s, '02 / Module 0', 'Use the factory-control analogy to ask better questions', 'The analogy helps locate responsibilities and bottlenecks.');
box(s, 'AI layer', 0.95, 1.7, 2.0, 0.55, C.panel2, C.cyan, 16); box(s, 'Controls analogy', 3.45, 1.7, 3.0, 0.55, C.panel2, C.green, 16); box(s, 'Engineering question', 7.1, 1.7, 4.1, 0.55, C.panel2, C.gold, 16);
const rows = [['Inference', 'Run controller on live signals', 'How fast is one answer?'], ['Tools', 'Historian / alarms / manuals', 'What evidence is authoritative?'], ['Inference engine', 'Runtime executing the controller', 'Where is the queue or waste?'], ['Evals', 'FAT / SAT / SPC charts', 'How do we know it works?']];
rows.forEach((r, i) => { const y=2.5+i*0.78; box(s, r[0], 0.95, y, 2.0, 0.55, C.panel, C.ink, 14); box(s, r[1], 3.45, y, 3.0, 0.55, C.panel, C.ink, 14); box(s, r[2], 7.1, y, 4.1, 0.55, C.panel, C.ink, 14); });
s.addText('Checkpoint: if demand goes 10×, which layer queues first—and which metric proves it?', { x: 1.0, y: 6.1, w: 11.2, h: 0.35, fontSize: 19, color: C.gold, align: 'center', margin: 0 }); footer(s, n++); note(s, ['Local course module: modules/00_foundations.md']);

s = pptx.addSlide(); bg(s); header(s, '03 / Module 1', 'Attention is selective information routing', 'A transformer repeatedly mixes context, then transforms features.');
arrow(s, 1.8, 2.45, 2.5, 2.45); arrow(s, 3.65, 2.45, 4.35, 2.45); arrow(s, 5.65, 2.45, 6.35, 2.45); arrow(s, 7.6, 2.45, 8.25, 2.45); arrow(s, 9.65, 2.45, 10.3, 2.45);
box(s, 'Tokens', 0.75, 2.0, 1.1, 0.9); box(s, 'Embeddings', 2.55, 2.0, 1.15, 0.9); box(s, 'Q · K · V', 4.4, 2.0, 1.25, 0.9, C.panel2, C.cyan); box(s, 'Scores →\nweights', 6.4, 2.0, 1.25, 0.9); box(s, 'Weighted\nvalues', 8.3, 2.0, 1.3, 0.9); box(s, 'Residual +\nMLP', 10.35, 2.0, 1.35, 0.9, C.panel2, C.green);
s.addText('Q = what am I looking for?     K = what do I advertise?     V = what do I pass forward?', { x: 1.0, y: 3.65, w: 11.2, h: 0.5, fontSize: 20, bold: true, color: C.gold, align: 'center', margin: 0, fit: 'shrink' });
bullets(s, ['Residuals preserve a stable signal path', 'Layer norm stabilizes activation scale', 'MLP reshapes features at each position', 'Position information preserves order'], 1.25, 4.75, 10.7, 1.3, 17); footer(s, n++); note(s, ['3Blue1Brown: https://www.3blue1brown.com/lessons/attention/', 'Local course module: modules/01_transformer_internals.md']);

s = pptx.addSlide(); bg(s); header(s, '04 / Module 1', 'The equation is a routing recipe', 'Read it left to right; each operation has a job.');
s.addText('attention(Q,K,V) = softmax(QKᵀ / √dₖ) V', { x: 0.95, y: 1.9, w: 11.3, h: 0.7, fontSize: 28, bold: true, color: C.cyan, align: 'center', margin: 0, fit: 'shrink' });
const eq = [['QKᵀ', 'compare every query with every key'], ['÷ √dₖ', 'keep scores numerically manageable'], ['softmax', 'turn scores into weights that sum to 1'], ['× V', 'gather content according to relevance']];
eq.forEach((r,i)=>{ const y=3.0+i*0.65; box(s, r[0], 1.5, y, 1.35, 0.48, C.panel2, C.gold, 16); s.addText(r[1], { x: 3.2, y: y+0.07, w: 7.8, h: 0.3, fontSize: 17, color: C.ink, margin: 0 }); });
s.addText('Maintenance-meeting analogy: every token asks a question, advertises expertise, and shares only the relevant information.', { x: 1.05, y: 6.0, w: 11.1, h: 0.42, fontSize: 17, color: C.muted, align: 'center', margin: 0, fit: 'shrink' }); footer(s, n++); note(s, ['3Blue1Brown: https://www.3blue1brown.com/lessons/attention/', 'PyTorch SDPA docs: https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html']);

s = pptx.addSlide(); bg(s); header(s, '05 / Lab 1', 'Tokenization turns text into model-sized pieces', 'Run the toy inspector before reaching for a production tokenizer.');
arrow(s, 2.45, 2.45, 3.35, 2.45); arrow(s, 5.4, 2.45, 6.25, 2.45); arrow(s, 8.25, 2.45, 9.05, 2.45);
box(s, 'industrialization', 0.8, 2.0, 1.65, 0.9); box(s, '[industrial,\nization]', 3.4, 2.0, 1.95, 0.9, C.panel2, C.cyan); box(s, '[17, 42]', 6.3, 2.0, 1.75, 0.9); box(s, 'model context', 9.1, 2.0, 1.8, 0.9, C.panel2, C.green);
s.addText('python labs/01_tokenization/token_inspector.py', { x: 1.1, y: 3.75, w: 10.9, h: 0.5, fontSize: 21, bold: true, color: C.gold, align: 'center', margin: 0 });
bullets(s, ['This lab uses a tiny greedy vocabulary so it works offline.', 'Real systems commonly use BPE or SentencePiece-style tokenizers.', 'Token count drives context limits, latency, and cost.'], 1.25, 4.75, 10.6, 1.35, 17); footer(s, n++); note(s, ['Hugging Face Tokenizers docs: https://huggingface.co/docs/tokenizers/en/index', 'Local lab: labs/01_tokenization/token_inspector.py']);

s = pptx.addSlide(); bg(s); header(s, '06 / Module 2', 'Generation is a controlled next-token loop', 'The model emits logits; decoding decides what happens next.');
arrow(s, 2.2, 2.45, 2.9, 2.45); arrow(s, 4.45, 2.45, 5.15, 2.45); arrow(s, 6.95, 2.45, 7.65, 2.45); arrow(s, 9.55, 2.45, 10.2, 2.45); arrow(s, 10.95, 3.0, 5.1, 4.55, C.green);
box(s, 'Context\ntokens', 0.8, 2.0, 1.4, 0.9); box(s, 'Transformer\nforward pass', 3.0, 2.0, 1.5, 0.9); box(s, 'Logits\n(vocabulary scores)', 5.25, 2.0, 1.65, 0.9, C.panel2, C.cyan); box(s, 'Decode\nsettings', 7.75, 2.0, 1.65, 0.9); box(s, 'Next\ntoken', 10.3, 2.0, 1.3, 0.9, C.panel2, C.green);
box(s, 'Append token and repeat until stop', 4.2, 4.05, 3.0, 0.75, C.panel2, C.gold, 16); s.addText('Autoregressive = the chosen token becomes part of the next context.', { x: 1.05, y: 5.7, w: 11.2, h: 0.35, fontSize: 18, color: C.muted, align: 'center', margin: 0 }); footer(s, n++); note(s, ['Andrej Karpathy: https://www.youtube.com/watch?v=kCc8FmEb1nY', 'Local course module: modules/02_tokenization_generation.md']);

s = pptx.addSlide(); bg(s); header(s, '07 / Module 2', 'Decoding settings trade repeatability for variety', 'Choose the operating mode for the task, not by habit.');
box(s, 'Greedy\nmost likely', 0.9, 2.0, 2.0, 1.1, C.panel2, C.cyan, 18); box(s, 'Temperature ↓\nsharper', 3.35, 2.0, 2.0, 1.1, C.panel, C.green, 18); box(s, 'Temperature ↑\nflatter', 5.8, 2.0, 2.0, 1.1, C.panel, C.gold, 18); box(s, 'Top-k / top-p\nfilter candidates', 8.25, 2.0, 2.0, 1.1, C.panel, C.red, 18); box(s, 'Output\nrepeatable ↔ varied', 10.7, 2.0, 1.7, 1.1, C.panel2, C.ink, 16);
s.addText('Extraction / structured output', { x: 1.0, y: 4.0, w: 3.0, h: 0.35, fontSize: 16, color: C.cyan, margin: 0, align: 'center' }); s.addText('Brainstorming', { x: 5.3, y: 4.0, w: 3.0, h: 0.35, fontSize: 16, color: C.gold, margin: 0, align: 'center' }); s.addText('Sampling controls', { x: 8.9, y: 4.0, w: 2.9, h: 0.35, fontSize: 16, color: C.red, margin: 0, align: 'center' });
bullets(s, ['More randomness is not more intelligence.', 'Plausible text is not proof of truth.', 'Grounding, tools, citations, and evals are system controls.'], 1.2, 5.15, 10.8, 1.1, 17); footer(s, n++); note(s, ['Hugging Face Course: https://huggingface.co/learn/nlp-course/chapter1/1', 'Local course module: modules/02_tokenization_generation.md']);

s = pptx.addSlide(); bg(s); header(s, '08 / Integration', 'Trace one factory question through all four layers', 'The useful skill is connecting mechanism to system behavior.');
arrow(s, 2.1, 2.3, 3.0, 2.3); arrow(s, 4.6, 2.3, 5.5, 2.3); arrow(s, 7.1, 2.3, 8.0, 2.3); arrow(s, 9.6, 2.3, 10.5, 2.3);
box(s, 'Operator\n“Why did Line 3 stop?”', 0.7, 1.8, 1.45, 1.0); box(s, 'Tool\nalarm history', 3.0, 1.8, 1.6, 1.0); box(s, 'Tokenizer\nIDs + positions', 5.5, 1.8, 1.6, 1.0); box(s, 'Transformer\nattention + MLP', 8.0, 1.8, 1.6, 1.0); box(s, 'Decode + validate\nevidence-backed answer', 10.5, 1.8, 1.9, 1.0, C.panel2, C.green, 14);
box(s, 'Observe: p95 latency • cost/request • answer success • citation validity', 2.45, 4.35, 8.4, 0.8, C.panel2, C.gold, 18); s.addText('If the historian fails, the assistant should say so—not invent a trend.', { x: 1.0, y: 5.75, w: 11.3, h: 0.35, fontSize: 19, color: C.red, bold: true, align: 'center', margin: 0 }); footer(s, n++); note(s, ['Local companion guide: lessons/modules_0_2_lab_1_learning_plan.md']);

s = pptx.addSlide(); bg(s); header(s, '09 / Keep going', 'The four-question refresher', 'Use these prompts whenever a new AI system feels confusing.');
const qs = [['1', 'Where is the system boundary?', 'What do we own, and what is an external dependency?'], ['2', 'What is being routed?', 'Data between layers, information between tokens, or requests between models?'], ['3', 'What is the bottleneck?', 'Compute, memory, queueing, token count, or quality?'], ['4', 'What proves it works?', 'A metric, an eval, a citation, or a safe fallback?']];
qs.forEach((r,i)=>{ const y=1.75+i*1.15; s.addShape(S.ellipse,{x:0.95,y:y+0.06,w:0.55,h:0.55,fill:{color:C.cyan},line:{color:C.cyan}}); s.addText(r[0],{x:0.95,y:y+0.17,w:0.55,h:0.2,fontSize:15,bold:true,color:C.bg,align:'center',margin:0}); s.addText(r[1],{x:1.8,y:y,w:3.4,h:0.35,fontSize:20,bold:true,color:C.ink,margin:0}); s.addText(r[2],{x:5.35,y:y+0.03,w:6.2,h:0.3,fontSize:16,color:C.muted,margin:0,fit:'shrink'}); });
s.addText('Next action: run Lab 1, explain the output aloud, then write the one-page architecture.', { x: 1.05, y: 6.45, w: 11.2, h: 0.3, fontSize: 17, color: C.gold, align: 'center', margin: 0 }); footer(s, n++); note(s, ['Local companion guide: lessons/modules_0_2_lab_1_learning_plan.md', 'Hugging Face Course: https://huggingface.co/learn/nlp-course/chapter1/1']);

pptx.writeFile({ fileName: '/Users/danielhernandez/Documents/GitHub/AiSystemsEngPlayground/slides/modules_0_2_lab_1_refresher.pptx' });
