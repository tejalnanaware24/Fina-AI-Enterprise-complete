import React, {useState} from 'react'
import { analyze } from './api/aiService'

export default function App(){
  const [metrics, setMetrics] = useState({revenue:50000, expenses:30000})
  const [resp, setResp] = useState(null)

  const runAnalysis = async () => {
    const r = await analyze(metrics)
    setResp(r)
  }

  return (
    <div style={{padding:24, fontFamily:'Arial'}}>
      <h1>Fina-AI Enterprise — MVP Frontend</h1>
      <div>
        <label>Revenue: </label>
        <input type='number' value={metrics.revenue} onChange={e=>setMetrics({...metrics, revenue: Number(e.target.value)})} />
      </div>
      <div>
        <label>Expenses: </label>
        <input type='number' value={metrics.expenses} onChange={e=>setMetrics({...metrics, expenses: Number(e.target.value)})} />
      </div>
      <button onClick={runAnalysis} style={{marginTop:12}}>Run AI Analysis</button>

      {resp && (
        <pre style={{marginTop:12, background:'#f4f4f4', padding:12}}>{JSON.stringify(resp, null, 2)}</pre>
      )}
    </div>
  )
}
