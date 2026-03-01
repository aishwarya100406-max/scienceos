import { useState } from 'react'
import { Search, Loader2, ExternalLink, BookOpen } from 'lucide-react'

export default function SearchPage() {
  const [query, setQuery] = useState('')
  const [loading, setLoading] = useState(false)
  const [results, setResults] = useState<any[]>([])
  
  const handleSearch = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!query.trim()) return
    
    setLoading(true)
    try {
      console.log('Searching for:', query)
      const response = await fetch('/api/literature/search', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query, max_results: 20 })
      })
      
      console.log('Response status:', response.status)
      const data = await response.json()
      console.log('Response data:', data)
      
      setResults(data.papers || [])
      
      if (!data.papers || data.papers.length === 0) {
        console.warn('No papers returned from API')
      }
    } catch (error) {
      console.error('Search error:', error)
      alert('Search failed. Check console for details.')
    } finally {
      setLoading(false)
    }
  }
  
  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="text-center space-y-3">
        <h1 className="text-4xl font-bold bg-gradient-to-r from-blue-400 to-cyan-400 bg-clip-text text-transparent">
          Literature Search
        </h1>
        <p className="text-gray-400">AI-powered semantic search across scientific papers</p>
      </div>
      
      {/* Search Bar */}
      <form onSubmit={handleSearch} className="flex gap-3">
        <div className="flex-1 relative group">
          <Search className="absolute left-4 top-1/2 transform -translate-y-1/2 text-gray-500 w-5 h-5 group-focus-within:text-purple-400 transition-colors" />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search for papers, topics, or research questions..."
            className="w-full pl-12 pr-4 py-4 bg-gray-800/50 backdrop-blur-sm border border-gray-700 rounded-xl text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-purple-500 focus:border-transparent transition-all"
          />
        </div>
        <button
          type="submit"
          disabled={loading}
          className="px-8 py-4 bg-gradient-to-r from-purple-500 to-pink-500 text-white rounded-xl font-medium hover:shadow-lg hover:shadow-purple-500/50 disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2 transition-all duration-200 transform hover:scale-105 disabled:transform-none"
        >
          {loading ? (
            <>
              <Loader2 className="w-5 h-5 animate-spin" />
              Searching...
            </>
          ) : (
            <>
              <Search className="w-5 h-5" />
              Search
            </>
          )}
        </button>
      </form>
      
      {/* Results */}
      {results.length > 0 && (
        <div className="space-y-4">
          <div className="flex items-center justify-between">
            <p className="text-sm text-gray-400">
              Found <span className="text-purple-400 font-semibold">{results.length}</span> papers
            </p>
          </div>
          
          <div className="space-y-4">
            {results.map((paper) => (
              <div
                key={paper.id}
                className="group bg-gray-800/50 backdrop-blur-sm border border-gray-700/50 rounded-xl p-6 hover:border-purple-500/50 transition-all duration-200 transform hover:scale-[1.02]"
              >
                <div className="flex items-start justify-between gap-4">
                  <div className="flex-1 space-y-3">
                    {/* Title */}
                    <h3 className="text-xl font-semibold text-white group-hover:text-purple-300 transition-colors">
                      {paper.title}
                    </h3>
                    
                    {/* Abstract */}
                    <p className="text-gray-300 text-sm leading-relaxed">
                      {paper.abstract?.substring(0, 300)}...
                    </p>
                    
                    {/* Metadata */}
                    <div className="flex flex-wrap items-center gap-3 text-sm">
                      {/* Authors */}
                      {paper.authors && paper.authors.length > 0 && (
                        <span className="text-gray-400">
                          {paper.authors.slice(0, 3).map((a: any) => a.name).join(', ')}
                          {paper.authors.length > 3 && ` +${paper.authors.length - 3} more`}
                        </span>
                      )}
                      
                      {/* Category */}
                      {paper.categories && paper.categories[0] && (
                        <span className="px-3 py-1 bg-purple-500/20 text-purple-300 rounded-full text-xs">
                          {paper.categories[0]}
                        </span>
                      )}
                      
                      {/* Similarity Score */}
                      {paper.similarity && (
                        <span className="px-3 py-1 bg-blue-500/20 text-blue-300 rounded-full text-xs">
                          {Math.round(paper.similarity * 100)}% match
                        </span>
                      )}
                    </div>
                  </div>
                  
                  {/* Action Button */}
                  {paper.url && (
                    <a
                      href={paper.url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="flex-shrink-0 p-3 bg-gradient-to-r from-purple-500 to-pink-500 text-white rounded-lg hover:shadow-lg hover:shadow-purple-500/50 transition-all duration-200 transform hover:scale-110"
                      title="Open paper"
                    >
                      <ExternalLink className="w-5 h-5" />
                    </a>
                  )}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
      
      {/* No Results */}
      {!loading && results.length === 0 && query && (
        <div className="text-center py-16">
          <BookOpen className="w-16 h-16 mx-auto mb-4 text-gray-600" />
          <p className="text-gray-400 text-lg">No results found for "{query}"</p>
          <p className="text-gray-500 text-sm mt-2">Try different keywords or broader terms</p>
        </div>
      )}
      
      {/* Empty State */}
      {!loading && results.length === 0 && !query && (
        <div className="text-center py-16">
          <Search className="w-16 h-16 mx-auto mb-4 text-gray-600" />
          <p className="text-gray-400 text-lg">Start searching for scientific papers</p>
          <p className="text-gray-500 text-sm mt-2">Enter keywords, topics, or research questions above</p>
        </div>
      )}
    </div>
  )
}
