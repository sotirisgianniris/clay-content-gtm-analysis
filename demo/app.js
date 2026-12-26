(async () => {
  const data = await fetch('./data.json').then(r => r.json());
  const { dims, quarters, posts, meta } = data;
  const $ = id => document.getElementById(id);
  const fmt = n => n.toLocaleString('en-US');
  const LABELS = {
    text_or_link_or_poll: 'text / link / poll', image: 'image', video: 'video', carousel: 'carousel',
    tactical_advice: 'tactical advice', pov_argument: 'point of view', workflow_teardown: 'workflow teardown', results_proof: 'results proof',
    quip_filler: 'quip / filler', product_announcement: 'product announcement', framework: 'framework', event: 'event', owned_media: 'owned media',
    personal_narrative: 'personal story', tool_review: 'tool review', own_launch_or_pitch: 'own launch / pitch', lead_magnet_drop: 'lead magnet',
    audience_question: 'audience question', company_hype: 'company hype', artifact_teardown: 'artifact teardown', hiring: 'hiring', other: 'other',
    none: 'none', self_reported_number: 'self-reported number', screenshot_of_artifact: 'screenshot of the work', third_party_citation: 'third-party citation',
    stated_sample_size: 'stated sample size', named_client_with_numbers: 'named client + numbers',
    in_post_link: 'link in post', link_in_comments: 'link in comments', soft_dm: 'soft "DM me"', comment_keyword_gate: 'comment a keyword',
    service_pitch_footer: 'service pitch footer', owned_channel_subscribe: 'subscribe / follow', engagement_gate: 'like + comment gate',
    dm_keyword_gate: 'DM a keyword', connect_required: 'connect to get it'
  };
  const label = v => LABELS[v] || v.replace(/_/g, ' ');
  const GROUPS = [['content_type', 'content type', 2], ['format', 'format', 1], ['proof_mechanism', 'proof', 3], ['extraction_mechanic', 'call to action', 4]];
  const METRICS = [['median', 'median engagement'], ['mean', 'avg engagement'], ['comments', 'avg comments'], ['count', 'posts']];
  const years = [...new Set(quarters.map(q => q.slice(0, 4)))];
  const state = { group: 'content_type', metric: 'median', formats: new Set(dims.format.map((_, i) => i)), from: years[0], to: years[years.length - 1], q: '', focus: null };

  // Stats
  $('stats').innerHTML = [
    ['posts analysed', fmt(meta.posts)], ['creators', meta.creators], ['years', '3'],
    ['reactions', fmt(meta.likes)], ['comments', fmt(meta.comments)], ['label accuracy', `${Math.round(meta.holdout * 100)}%`]
  ].map(([k, v]) => `<div><dt>${k}</dt><dd>${v}</dd></div>`).join('');

  // Controls
  const seg = (el, items, key) => {
    el.innerHTML = items.map(([v, l]) => `<button type="button" data-v="${v}" aria-pressed="${state[key] === v}">${l}</button>`).join('');
    el.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      state[key] = b.dataset.v; if (key === 'group') state.focus = null;
      el.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
      render();
    });
  };
  seg($('group'), GROUPS.map(([k, l]) => [k, l]), 'group');
  seg($('metric'), METRICS, 'metric');
  $('formats').innerHTML = dims.format.map((f, i) => `<button type="button" data-i="${i}" aria-pressed="true">${label(f)}</button>`).join('');
  $('formats').addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    const i = +b.dataset.i;
    if (state.formats.has(i) && state.formats.size > 1) state.formats.delete(i); else state.formats.add(i);
    b.setAttribute('aria-pressed', state.formats.has(i));
    render();
  });
  for (const id of ['from', 'to']) {
    $(id).innerHTML = years.map(y => `<option${y === state[id] ? ' selected' : ''}>${y}</option>`).join('');
    $(id).addEventListener('change', e => { state[id] = e.target.value; render(); });
  }
  $('q').addEventListener('input', e => { state.q = e.target.value.trim().toLowerCase(); render(); });

  const median = a => { if (!a.length) return 0; const s = [...a].sort((x, y) => x - y), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };
  const stat = (list, metric) => {
    if (metric === 'count') return list.length;
    if (metric === 'comments') return list.reduce((s, p) => s + p[6], 0) / (list.length || 1);
    const eng = list.map(p => p[5] + p[6]);
    return metric === 'median' ? median(eng) : eng.reduce((s, v) => s + v, 0) / (eng.length || 1);
  };
  const inFilter = p => {
    const y = quarters[p[0]].slice(0, 4);
    return state.formats.has(p[1]) && y >= state.from && y <= state.to;
  };

  function render() {
    const [gKey, , col] = GROUPS.find(g => g[0] === state.group);
    const base = posts.filter(inFilter);
    const buckets = dims[gKey].map((v, i) => ({ v, i, list: base.filter(p => p[col] === i) }))
      .filter(b => b.list.length >= 15 && label(b.v).includes(state.q))
      .map(b => ({ ...b, val: stat(b.list, state.metric) }))
      .sort((a, b) => b.val - a.val);
    const max = Math.max(1, ...buckets.map(b => b.val));
    $('note').textContent = `${fmt(base.length)} posts in the filter · categories with fewer than 15 posts hidden`;
    $('bars').innerHTML = buckets.length ? buckets.map(b => `<li><button type="button" data-i="${b.i}" aria-pressed="${state.focus === b.i}">
        <span>${label(b.v)}</span><span class="bar-track"><span class="bar-fill" style="width:${(b.val / max) * 100}%"></span></span>
        <span class="bar-val">${state.metric === 'count' ? fmt(b.val) : fmt(Math.round(b.val))}</span><span class="bar-n">${fmt(b.list.length)} posts</span></button></li>`).join('')
      : '<li class="empty">No category matches.</li>';
    const focusList = state.focus == null ? base : base.filter(p => p[col] === state.focus);
    const qs = quarters.map((q, i) => ({ q, list: focusList.filter(p => p[0] === i) })).filter(x => x.q.slice(0, 4) >= state.from && x.q.slice(0, 4) <= state.to);
    const tm = state.metric === 'count' ? 'count' : state.metric;
    const vals = qs.map(x => (x.list.length >= 5 || tm === 'count' ? stat(x.list, tm) : 0));
    const tmax = Math.max(1, ...vals);
    $('trend').innerHTML = vals.map(v => `<span style="height:${Math.max(2, (v / tmax) * 100)}%" data-v="${v ? fmt(Math.round(v)) : ''}"></span>`).join('');
    $('trend').setAttribute('aria-label', `${METRICS.find(m => m[0] === tm)[1]} by quarter`);
    $('trend-axis').innerHTML = qs.map(x => `<span>${x.q.replace('-', ' ')}</span>`).join('');
    $('trend-label').textContent = `${METRICS.find(m => m[0] === tm)[1]} by quarter · ${state.focus == null ? 'all posts in the filter' : label(dims[gKey][state.focus])}`;
  }
  $('bars').addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    const i = +b.dataset.i; state.focus = state.focus === i ? null : i; render();
  });
  render();

  // Findings, computed from the full dataset
  const all = posts, avgEng = l => Math.round(stat(l, 'mean'));
  const pick = (key, col, v) => all.filter(p => p[col] === dims[key].indexOf(v));
  const noProof = pick('proof_mechanism', 3, 'none'), named = pick('proof_mechanism', 3, 'named_client_with_numbers');
  const text = pick('format', 1, 'text_or_link_or_poll'), carousel = pick('format', 1, 'carousel');
  const gate = pick('extraction_mechanic', 4, 'comment_keyword_gate'), link = pick('extraction_mechanic', 4, 'in_post_link');
  const edu = all.filter(p => ['tactical_advice', 'workflow_teardown', 'framework', 'tool_review', 'artifact_teardown'].includes(dims.content_type[p[2]]));
  $('findings').innerHTML = [
    [`${Math.round((noProof.length / all.length) * 100)}%`, `of posts show no proof at all. Only ${(named.length / all.length * 100).toFixed(1)}% name a client with numbers, and those average ${avgEng(named)} engagements versus ${avgEng(noProof)} for posts with no proof.`],
    [`${avgEng(text)} vs ${avgEng(carousel)}`, `average engagement for text posts versus carousels. Carousels were the weakest format in this corpus.`],
    [`${avgEng(gate)} vs ${avgEng(link)}`, `average engagement when the post asks readers to comment a keyword, versus a plain link in the post. The gate asks for comments, so it inflates the number by design.`],
    [`${Math.round((edu.length / all.length) * 100)}%`, `of all posts teach something: tactical advice, workflow teardowns, frameworks, tool reviews. Education is the largest single job of GTM content.`]
  ].map(([b, t]) => `<li><b>${b}</b><span>${t}</span></li>`).join('');
})();
