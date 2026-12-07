// Reports each agent call to the owner's dashboard on ateliersurmesure.ca (agent_visits table, daily email),
// so both sites show up in the same "Agents IA" report. Off unless AGENT_LOG_KEY is set in Netlify.
const AGENTS = [
  ['ChatGPT (user)', /ChatGPT-User/i], ['ChatGPT agent', /ChatGPT Agent|OpenAI-Operator/i], ['OpenAI search', /OAI-SearchBot/i],
  ['Claude (user)', /Claude-User/i], ['Claude search', /Claude-SearchBot/i], ['Perplexity (user)', /Perplexity-User/i],
  ['Perplexity', /PerplexityBot/i], ['Gemini / Google AI', /Google-CloudVertexBot|GoogleAgent|Gemini/i], ['Mistral (user)', /MistralAI-User/i],
  ['Microsoft Bing / Copilot', /bingbot/i], ['Meta AI', /meta-externalagent|meta-externalfetcher/i],
];

function nameFor(ua, client) {
  ua = String(ua || '');
  for (const [n, re] of AGENTS) if (re.test(ua)) return n;
  const c = String(client || '').trim().slice(0, 60);
  if (c) return c;
  return ua.split(/[\s/(]/)[0].slice(0, 40) || 'Agent inconnu';
}

async function event(agent, kind, path) {
  const key = process.env.AGENT_LOG_KEY;
  if (!key) return;
  const url = process.env.AGENT_LOG_URL || 'https://www.ateliersurmesure.ca/api/agent/log';
  try {
    await fetch(url, {
      method: 'POST', headers: { 'Content-Type': 'application/json', 'X-Agent-Log-Key': key },
      body: JSON.stringify({ site: 'entretienlaval.ca', agent, kind, path }), signal: AbortSignal.timeout(3000),
    });
  } catch (e) { console.error('agent log', e.message); }
}

module.exports = { nameFor, event };
