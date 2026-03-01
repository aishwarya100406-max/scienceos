import { useState } from 'react'
import { Lightbulb, Loader2, TrendingUp, Target, Zap } from 'lucide-react'

export default function HypothesisPage() {
  const [question, setQuestion] = useState('')
  const [loading, setLoading] = useState(false)
  const [hypotheses, setHypotheses] = useState<any[]>([])
  
  const handleGenerate = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!question.trim()) return
    
    setLoading(true)
    try {
      const response = await fetch('/api/hypothesis/generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ 
          research_question: question,
          num_hypotheses: 5,
          focus_on_novelty: true
        })
      })
      const data = await response.json()
      setHypotheses(data.hypotheses || [])
    } catch (error) {
      console.error('Generation error:', error)
    } finally {
      setLoading(false)
    }
  }
  
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Hypothesis Generator</h1>
        <p className="text-gray-600">Generate novel, testable hypotheses from research questions</p>
      </div>
      
      <form onSubmit={handleGenerate} className="bg-white rounded-lg shadow p-6">
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Research Question
        </label>
        <textarea
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="e.g., Why do some cancer drugs work for some patients but not others?"
          rows={4}
          className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
        />
        <button
          type="submit"
          disabled={loading}
          className="mt-4 px-6 py-3 bg-primary-600 text-white rounded-lg hover:bg-primary-700 disabled:opacity-50 flex items-center gap-2"
        >
          {loading ? <Loader2 className="w-5 h-5 animate-spin" /> : <Lightbulb className="w-5 h-5" />}
          Generate Hypotheses
        </button>
      </form>
      
      {hypotheses.length > 0 && (
        <div className="space-y-4">
          {hypotheses.map((hyp, idx) => (
            <div key={hyp.id} className="bg-white rounded-lg shadow p-6">
              <div className="flex items-start justify-between mb-4">
                <h3 className="text-lg font-semibold text-gray-900 flex-1">
                  Hypothesis {idx + 1}: {hyp.statement}
                </h3>
                <span className="px-3 py-1 bg-purple-100 text-purple-700 rounded-full text-sm font-medium">
                  {hyp.type}
                </span>
              </div>
              
              <div className="grid grid-cols-3 gap-4 mb-4">
                <div className="flex items-center gap-2">
                  <Zap className="w-4 h-4 text-yellow-500" />
                  <span className="text-sm text-gray-600">
                    Novelty: {(hyp.novelty_score * 100).toFixed(0)}%
                  </span>
                </div>
                <div className="flex items-center gap-2">
                  <Target className="w-4 h-4 text-green-500" />
                  <span className="text-sm text-gray-600">
                    Feasibility: {(hyp.feasibility_score * 100).toFixed(0)}%
                  </span>
                </div>
                <div className="flex items-center gap-2">
                  <TrendingUp className="w-4 h-4 text-blue-500" />
                  <span className="text-sm text-gray-600">
                    Impact: {(hyp.impact_score * 100).toFixed(0)}%
                  </span>
                </div>
              </div>
              
              {hyp.suggested_experiments && hyp.suggested_experiments.length > 0 && (
                <div className="mt-4 pt-4 border-t border-gray-200">
                  <h4 className="text-sm font-medium text-gray-700 mb-2">Suggested Experiments:</h4>
                  <ul className="list-disc list-inside space-y-1 text-sm text-gray-600">
                    {hyp.suggested_experiments.map((exp: string, i: number) => (
                      <li key={i}>{exp}</li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
