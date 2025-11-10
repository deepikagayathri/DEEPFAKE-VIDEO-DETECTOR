import React, { useState, useRef } from 'react'
import { useAuth } from '../context/AuthContext'
import Navbar from '../components/Navbar'
import { Upload, Video, CheckCircle2, XCircle, Loader2, History } from 'lucide-react'
import axios from 'axios'

const API_URL = 'http://localhost:8000'

function Dashboard() {
  const [file, setFile] = useState(null)
  const [preview, setPreview] = useState(null)
  const [analyzing, setAnalyzing] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')
  const [history, setHistory] = useState([])
  const [showHistory, setShowHistory] = useState(false)
  const fileInputRef = useRef(null)

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0]
    if (selectedFile) {
      setFile(selectedFile)
      setResult(null)
      setError('')
      
      // Create preview
      const videoUrl = URL.createObjectURL(selectedFile)
      setPreview(videoUrl)
    }
  }

  const handleDrop = (e) => {
    e.preventDefault()
    const droppedFile = e.dataTransfer.files[0]
    if (droppedFile && droppedFile.type.startsWith('video/')) {
      setFile(droppedFile)
      setResult(null)
      setError('')
      
      const videoUrl = URL.createObjectURL(droppedFile)
      setPreview(videoUrl)
    }
  }

  const handleDragOver = (e) => {
    e.preventDefault()
  }

  const handleAnalyze = async () => {
    if (!file) {
      setError('Please select a video file')
      return
    }

    setAnalyzing(true)
    setError('')
    setResult(null)

    try {
      const formData = new FormData()
      formData.append('file', file)

      const response = await axios.post(`${API_URL}/analyze`, formData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
      })

      setResult(response.data)
      fetchHistory()
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to analyze video')
    } finally {
      setAnalyzing(false)
    }
  }

  const fetchHistory = async () => {
    try {
      const response = await axios.get(`${API_URL}/history`)
      setHistory(response.data.history)
    } catch (err) {
      console.error('Failed to fetch history:', err)
    }
  }

  React.useEffect(() => {
    if (showHistory) {
      fetchHistory()
    }
  }, [showHistory])

  return (
    <div className="min-h-screen">
      <Navbar onHistoryClick={() => setShowHistory(true)} />
      
      <div className="container mx-auto px-4 py-8 max-w-6xl">
        <div className="text-center mb-8 animate-fadeIn">
          <h1 className="text-5xl font-bold mb-4 bg-gradient-to-r from-purple-400 via-pink-400 to-purple-400 bg-clip-text text-transparent">
            DeepFake Detector
          </h1>
          <p className="text-gray-300 text-lg">Upload a video to detect if it's real or fake</p>
        </div>

        <div className="grid md:grid-cols-2 gap-8">
          {/* Upload Section */}
          <div className="backdrop-blur-xl bg-white/10 rounded-2xl shadow-2xl p-6 border border-white/20 animate-fadeIn">
            <h2 className="text-2xl font-semibold mb-4 flex items-center gap-2">
              <Upload size={24} />
              Upload Video
            </h2>

            <div
              onDrop={handleDrop}
              onDragOver={handleDragOver}
              className="border-2 border-dashed border-white/20 rounded-xl p-8 text-center cursor-pointer hover:border-purple-500/50 transition mb-4"
              onClick={() => fileInputRef.current?.click()}
            >
              <input
                ref={fileInputRef}
                type="file"
                accept="video/*"
                onChange={handleFileChange}
                className="hidden"
              />
              
              {preview ? (
                <div className="space-y-4">
                  <video
                    src={preview}
                    controls
                    className="w-full rounded-lg max-h-64"
                  />
                  <p className="text-gray-300">{file?.name}</p>
                </div>
              ) : (
                <div className="space-y-4">
                  <Video size={48} className="mx-auto text-gray-400" />
                  <div>
                    <p className="text-gray-300 mb-2">Click to upload or drag and drop</p>
                    <p className="text-sm text-gray-500">MP4, AVI, MOV formats supported</p>
                  </div>
                </div>
              )}
            </div>

            <button
              onClick={handleAnalyze}
              disabled={!file || analyzing}
              className="w-full py-3 bg-gradient-to-r from-purple-600 to-pink-600 rounded-lg font-semibold text-white hover:from-purple-700 hover:to-pink-700 focus:outline-none focus:ring-2 focus:ring-purple-500 transition disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center gap-2"
            >
              {analyzing ? (
                <>
                  <Loader2 size={20} className="animate-spin" />
                  <span>Analyzing...</span>
                </>
              ) : (
                <>
                  <Upload size={20} />
                  <span>Analyze Video</span>
                </>
              )}
            </button>

            {error && (
              <div className="mt-4 p-3 rounded-lg bg-red-500/20 border border-red-500/50 text-red-200 text-sm">
                {error}
              </div>
            )}
          </div>

          {/* Results Section */}
          <div className="backdrop-blur-xl bg-white/10 rounded-2xl shadow-2xl p-6 border border-white/20 animate-fadeIn">
            <h2 className="text-2xl font-semibold mb-4">Analysis Result</h2>

            {result ? (
              <div className="space-y-6 animate-fadeIn">
                <div className={`p-6 rounded-xl ${
                  result.result === 'FAKE'
                    ? 'bg-red-500/20 border border-red-500/50'
                    : 'bg-green-500/20 border border-green-500/50'
                }`}>
                  <div className="flex items-center gap-3 mb-4">
                    {result.result === 'FAKE' ? (
                      <XCircle size={32} className="text-red-400" />
                    ) : (
                      <CheckCircle2 size={32} className="text-green-400" />
                    )}
                    <div>
                      <h3 className={`text-3xl font-bold ${
                        result.result === 'FAKE' ? 'text-red-400' : 'text-green-400'
                      }`}>
                        {result.result}
                      </h3>
                    </div>
                  </div>
                  
                  <div className="space-y-2">
                    <p className="text-gray-300">Confidence Score</p>
                    <div className="w-full bg-white/10 rounded-full h-3 overflow-hidden">
                      <div
                        className={`h-full transition-all duration-1000 ${
                          result.result === 'FAKE'
                            ? 'bg-gradient-to-r from-red-500 to-red-600'
                            : 'bg-gradient-to-r from-green-500 to-green-600'
                        }`}
                        style={{ width: `${(result.confidence * 100)}%` }}
                      />
                    </div>
                    <p className="text-right text-gray-300">{(result.confidence * 100).toFixed(1)}%</p>
                  </div>
                </div>
              </div>
            ) : (
              <div className="flex items-center justify-center h-64 text-gray-400">
                <div className="text-center">
                  <Video size={48} className="mx-auto mb-4 opacity-50" />
                  <p>Upload and analyze a video to see results here</p>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* History Modal */}
      {showHistory && (
        <div className="fixed inset-0 bg-black/50 backdrop-blur-sm z-50 flex items-center justify-center p-4">
          <div className="backdrop-blur-xl bg-white/10 rounded-2xl shadow-2xl p-6 border border-white/20 max-w-2xl w-full max-h-[80vh] overflow-y-auto animate-fadeIn">
            <div className="flex items-center justify-between mb-4">
              <h2 className="text-2xl font-semibold flex items-center gap-2">
                <History size={24} />
                Analysis History
              </h2>
              <button
                onClick={() => setShowHistory(false)}
                className="text-gray-400 hover:text-white transition"
              >
                <XCircle size={24} />
              </button>
            </div>

            <div className="space-y-2">
              {history.length > 0 ? (
                history.map((item, index) => (
                  <div
                    key={index}
                    className={`p-4 rounded-lg ${
                      item.result === 'FAKE'
                        ? 'bg-red-500/10 border border-red-500/30'
                        : 'bg-green-500/10 border border-green-500/30'
                    }`}
                  >
                    <div className="flex items-center justify-between">
                      <div className="flex-1">
                        <p className="font-medium text-white">{item.filename}</p>
                        <p className="text-sm text-gray-400">
                          {new Date(item.created_at).toLocaleString()}
                        </p>
                      </div>
                      <div className="text-right">
                        <p className={`font-bold ${
                          item.result === 'FAKE' ? 'text-red-400' : 'text-green-400'
                        }`}>
                          {item.result}
                        </p>
                        <p className="text-sm text-gray-400">
                          {(item.confidence * 100).toFixed(1)}%
                        </p>
                      </div>
                    </div>
                  </div>
                ))
              ) : (
                <p className="text-gray-400 text-center py-8">No analysis history yet</p>
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  )
}

export default Dashboard

