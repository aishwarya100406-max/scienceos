import { Link } from 'react-router-dom'
import { Search, MessageSquare, Sparkles, Zap, Brain, Rocket } from 'lucide-react'

export default function HomePage() {
  const features = [
    {
      icon: Search,
      title: 'Smart Search',
      description: 'Semantic search across millions of scientific papers with AI-powered relevance',
      gradient: 'from-blue-500 to-cyan-500',
      link: '/search'
    },
    {
      icon: MessageSquare,
      title: 'AI Chat',
      description: 'Ask questions and get intelligent answers from scientific literature',
      gradient: 'from-purple-500 to-pink-500',
      link: '/chat'
    }
  ]
  
  const stats = [
    { label: 'Papers Indexed', value: '900+', icon: Sparkles },
    { label: 'AI Models', value: '3', icon: Brain },
    { label: 'Response Time', value: '<2s', icon: Zap },
  ]
  
  return (
    <div className="space-y-16">
      {/* Hero Section */}
      <div className="text-center space-y-6 py-12 animate-fade-in">
        <div className="inline-flex items-center px-4 py-2 bg-purple-500/10 border border-purple-500/20 rounded-full text-purple-300 text-sm mb-4">
          <Rocket className="w-4 h-4 mr-2" />
          Powered by AI & Machine Learning
        </div>
        
        <h1 className="text-6xl font-bold">
          <span className="bg-gradient-to-r from-purple-400 via-pink-400 to-blue-400 bg-clip-text text-transparent">
            Discover Science
          </span>
          <br />
          <span className="text-white">
            at the Speed of Thought
          </span>
        </h1>
        
        <p className="text-xl text-gray-300 max-w-2xl mx-auto">
          AI-powered platform for exploring scientific literature, generating insights, 
          and accelerating research discovery
        </p>
        
        <div className="flex gap-4 justify-center pt-4">
          <Link
            to="/search"
            className="px-8 py-3 bg-gradient-to-r from-purple-500 to-pink-500 text-white rounded-lg font-medium hover:shadow-lg hover:shadow-purple-500/50 transition-all duration-200 transform hover:scale-105"
          >
            Start Searching
          </Link>
          <Link
            to="/chat"
            className="px-8 py-3 bg-gray-800 text-white rounded-lg font-medium border border-gray-700 hover:bg-gray-700 transition-all duration-200"
          >
            Try AI Chat
          </Link>
        </div>
      </div>
      
      {/* Stats */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {stats.map((stat, index) => (
          <div
            key={index}
            className="bg-gray-800/50 backdrop-blur-sm border border-gray-700/50 rounded-xl p-6 text-center hover:border-purple-500/50 transition-all duration-200 transform hover:scale-105"
          >
            <stat.icon className="w-8 h-8 mx-auto mb-3 text-purple-400" />
            <div className="text-3xl font-bold text-white mb-1">{stat.value}</div>
            <div className="text-sm text-gray-400">{stat.label}</div>
          </div>
        ))}
      </div>
      
      {/* Features */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        {features.map((feature, index) => (
          <Link
            key={index}
            to={feature.link}
            className="group relative bg-gray-800/50 backdrop-blur-sm border border-gray-700/50 rounded-2xl p-8 hover:border-purple-500/50 transition-all duration-300 transform hover:scale-105 overflow-hidden"
          >
            {/* Gradient overlay on hover */}
            <div className={`absolute inset-0 bg-gradient-to-br ${feature.gradient} opacity-0 group-hover:opacity-10 transition-opacity duration-300`}></div>
            
            <div className="relative">
              <div className={`inline-flex p-3 rounded-xl bg-gradient-to-br ${feature.gradient} mb-4`}>
                <feature.icon className="w-6 h-6 text-white" />
              </div>
              
              <h3 className="text-2xl font-bold text-white mb-3">{feature.title}</h3>
              <p className="text-gray-300">{feature.description}</p>
              
              <div className="mt-4 flex items-center text-purple-400 group-hover:text-purple-300 transition-colors">
                <span className="text-sm font-medium">Explore</span>
                <svg className="w-4 h-4 ml-2 group-hover:translate-x-1 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                </svg>
              </div>
            </div>
          </Link>
        ))}
      </div>
      
      {/* CTA Section */}
      <div className="bg-gradient-to-r from-purple-500/10 to-pink-500/10 border border-purple-500/20 rounded-2xl p-12 text-center">
        <h2 className="text-3xl font-bold text-white mb-4">
          Ready to accelerate your research?
        </h2>
        <p className="text-gray-300 mb-6 max-w-2xl mx-auto">
          Join researchers worldwide using AI to discover insights faster
        </p>
        <Link
          to="/search"
          className="inline-flex items-center px-8 py-3 bg-gradient-to-r from-purple-500 to-pink-500 text-white rounded-lg font-medium hover:shadow-lg hover:shadow-purple-500/50 transition-all duration-200 transform hover:scale-105"
        >
          <Sparkles className="w-5 h-5 mr-2" />
          Get Started Free
        </Link>
      </div>
    </div>
  )
}
