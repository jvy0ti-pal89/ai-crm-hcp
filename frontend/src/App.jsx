import React, { useState } from 'react'

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000'

export default function App() {
  const [form, setForm] = useState({
    doctor_name: '',
    hospital: '',
    speciality: '',
    interaction_type: '',
    products: '',
    discussion_notes: '',
    follow_up_date: ''
  })
  const [aiText, setAiText] = useState('')
  const [aiExtract, setAiExtract] = useState(null)
  const [message, setMessage] = useState('')

  const saveStructured = async () => {
    const body = { ...form }
    if (!body.doctor_name) {
      setMessage('Doctor name is required')
      return
    }
    const res = await fetch(`${API_BASE}/interactions/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body)
    })
    if (res.ok) {
      setMessage('Saved structured interaction')
      setForm({ doctor_name: '', hospital: '', speciality: '', interaction_type: '', products: '', discussion_notes: '', follow_up_date: '' })
    } else {
      const err = await res.text()
      setMessage('Error: ' + err)
    }
  }

  const sendAi = async () => {
    setMessage('Processing...')
    try {
      const res = await fetch(`${API_BASE}/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text: aiText })
      })
      if (!res.ok) {
        const t = await res.text()
        setMessage('AI extraction failed: ' + t)
        return
      }
      const data = await res.json()
      setAiExtract(data)
      setMessage('AI extraction ready — confirm & save')
    } catch (err) {
      setMessage('AI extraction error: ' + err.message)
    }
  }

  const confirmAiSave = async () => {
    if (!aiExtract || !aiExtract.doctor_name) {
      setMessage('AI extract missing doctor_name')
      return
    }
    const payload = {
      doctor_name: aiExtract.doctor_name,
      hospital: aiExtract.hospital,
      products: Array.isArray(aiExtract.products) ? aiExtract.products.join(', ') : aiExtract.products,
      discussion_notes: aiText,
      summary: aiExtract.summary,
      follow_up_date: null
    }
    const res = await fetch(`${API_BASE}/interactions/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    })
    if (res.ok) {
      setMessage('Saved AI-extracted interaction')
      setAiText('')
      setAiExtract(null)
    } else {
      setMessage('Save failed')
    }
  }

  return (
    <div className="container">
      <h1>Log HCP Interaction</h1>
      <div className="panel">
        <h2>Structured Form</h2>
        <label>Doctor Name</label>
        <input value={form.doctor_name} onChange={e => setForm({ ...form, doctor_name: e.target.value })} />
        <label>Hospital</label>
        <input value={form.hospital} onChange={e => setForm({ ...form, hospital: e.target.value })} />
        <label>Speciality</label>
        <input value={form.speciality} onChange={e => setForm({ ...form, speciality: e.target.value })} />
        <label>Interaction Type</label>
        <input value={form.interaction_type} onChange={e => setForm({ ...form, interaction_type: e.target.value })} />
        <label>Products (comma separated)</label>
        <input value={form.products} onChange={e => setForm({ ...form, products: e.target.value })} />
        <label>Notes</label>
        <textarea value={form.discussion_notes} onChange={e => setForm({ ...form, discussion_notes: e.target.value })} />
        <label>Follow-up Date</label>
        <input type="date" value={form.follow_up_date} onChange={e => setForm({ ...form, follow_up_date: e.target.value })} />
        <button onClick={saveStructured}>Save</button>
      </div>

      <div className="panel">
        <h2>AI Chat</h2>
        <textarea placeholder="Write or paste meeting notes here" rows={6} value={aiText} onChange={e => setAiText(e.target.value)} />
        <button onClick={sendAi}>Extract with AI</button>

        {aiExtract && (
          <div className="ai-result">
            <h3>✓ Extracted Information</h3>
            <div className="extract-row"><strong>Doctor:</strong> <span>{aiExtract.doctor_name || '—'}</span></div>
            <div className="extract-row"><strong>Hospital:</strong> <span>{aiExtract.hospital || '—'}</span></div>
            <div className="extract-row"><strong>Speciality:</strong> <span>{aiExtract.speciality || '—'}</span></div>
            <div className="extract-row"><strong>Products:</strong> <span>{Array.isArray(aiExtract.products) ? aiExtract.products.join(', ') : (aiExtract.products || '—')}</span></div>
            <div className="extract-row"><strong>Follow-up:</strong> <span>{aiExtract.follow_up || '—'}</span></div>
            <div className="extract-row"><strong>Summary:</strong>
              <div className="extract-summary">{aiExtract.summary || '—'}</div>
            </div>
            <div style={{ marginTop: 8 }}>
              <button onClick={confirmAiSave}>Confirm & Save</button>
            </div>
          </div>
        )}
      </div>

      <div className="status">{message}</div>
    </div>
  )
}
