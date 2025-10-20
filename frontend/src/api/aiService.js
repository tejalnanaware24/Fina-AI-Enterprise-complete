const BASE = import.meta.env.VITE_API_BASE || 'http://127.0.0.1:8000'

export async function analyze(metrics){
  const res = await fetch(`${BASE}/ai/analyze`, {
    method: 'POST',
    headers: {'Content-Type':'application/json'},
    body: JSON.stringify({metrics})
  })
  return res.json()
}
