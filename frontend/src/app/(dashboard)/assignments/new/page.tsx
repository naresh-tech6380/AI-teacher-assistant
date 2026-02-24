'use client'

import { useState } from 'react'
import { useForm } from 'react-hook-form'
import { zodResolver } from '@hookform/resolvers/zod'
import { z } from 'zod'
import { aiApi } from '@/lib/api'
import Button from '@/components/ui/Button'
import Input from '@/components/ui/Input'
import Card, { CardContent, CardDescription, CardTitle } from '@/components/ui/Card'
import PageContainer, { PageHeader } from '@/components/ui/PageContainer'
import Textarea from '@/components/ui/Textarea'
import Modal from '@/components/ui/Modal'
import LoadingSpinner from '@/components/ui/LoadingSpinner'

const assignmentSchema = z.object({
  subject: z.string().min(1, 'Subject is required'),
  grade: z.string().min(1, 'Grade is required'),
  topic: z.string().min(1, 'Topic is required'),
  difficulty: z.string().min(1, 'Difficulty is required'),
  duration: z.number().min(1, 'Duration must be at least 1 minute'),
  requirements: z.string().optional(),
})

type AssignmentFormData = z.infer<typeof assignmentSchema>

export default function NewAssignmentPage() {
  const [isGenerating, setIsGenerating] = useState(false)
  const [generatedContent, setGeneratedContent] = useState('')
  const [showResult, setShowResult] = useState(false)
  const [copySuccess, setCopySuccess] = useState(false)

  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm<AssignmentFormData>({
    resolver: zodResolver(assignmentSchema),
    defaultValues: {
      difficulty: 'medium',
      duration: 30,
    },
  })

  const onSubmit = async (data: AssignmentFormData) => {
    console.log('Submitting form data:', data)
    setIsGenerating(true)
    try {
      const response = await aiApi.generateAssignment({
        subject: data.subject,
        grade: data.grade,
        topic: data.topic,
        difficulty: data.difficulty,
        duration: data.duration,
        requirements: data.requirements,
      })
      
      console.log('Success response:', response.data)
      setGeneratedContent(response.data.content)
      setShowResult(true)
    } catch (error: any) {
      console.error('Full error object:', error)
      console.error('Error response:', error.response)
      console.error('Error message:', error.message)
      
      const errorMsg = error.response?.data?.detail || 
                      error.message || 
                      'Failed to generate assignment. Please try again.'
      alert(`Error: ${errorMsg}`)
    } finally {
      setIsGenerating(false)
    }
  }

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(generatedContent)
      setCopySuccess(true)
      setTimeout(() => setCopySuccess(false), 2000)
    } catch (err) {
      alert('Failed to copy to clipboard')
    }
  }

  const formatContent = (content: string) => {
    return content.split('\n').map((line, index) => {
      if (line.startsWith('## ')) {
        return <h2 key={index} className="text-2xl font-bold text-gray-900 mt-8 mb-4">{line.replace('## ', '')}</h2>
      } else if (line.startsWith('### ')) {
        return <h3 key={index} className="text-xl font-semibold text-gray-800 mt-6 mb-3">{line.replace('### ', '')}</h3>
      } else if (line.startsWith('- ')) {
        return <li key={index} className="ml-4 text-gray-700 mb-2">{line.replace('- ', '')}</li>
      } else if (line.match(/^\d+\./)) {
        return <div key={index} className="ml-4 text-gray-700 mb-2 font-medium">{line}</div>
      } else if (line.trim() === '') {
        return <br key={index} />
      } else {
        return <p key={index} className="text-gray-700 mb-3 leading-relaxed">{line}</p>
      }
    })
  }

  return (
    <PageContainer>
      <PageHeader
        title="Generate Assignment"
        description="Create AI-powered assignments for your students"
      />

      <div className="grid lg:grid-cols-2 gap-8">
        {/* Form Section */}
        <Card>
          <CardContent className="p-6">
            <CardTitle className="mb-6">Assignment Details</CardTitle>
            <form onSubmit={handleSubmit(onSubmit)} className="space-y-5">
              <Input
                label="Subject"
                placeholder="e.g., Mathematics, Science, History"
                error={errors.subject?.message}
                {...register('subject')}
              />

              <Input
                label="Grade Level"
                placeholder="e.g., Grade 8, High School, College"
                error={errors.grade?.message}
                {...register('grade')}
              />

              <Input
                label="Topic"
                placeholder="e.g., Quadratic Equations, Photosynthesis"
                error={errors.topic?.message}
                {...register('topic')}
              />

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1.5">
                    Difficulty Level
                  </label>
                  <select
                    {...register('difficulty')}
                    className="w-full px-4 py-2.5 rounded-lg border border-gray-300 focus:border-primary-500 focus:ring-2 focus:ring-primary-500 focus:ring-opacity-50 focus:outline-none"
                  >
                    <option value="easy">Easy</option>
                    <option value="medium">Medium</option>
                    <option value="hard">Hard</option>
                  </select>
                </div>

                <Input
                  label="Duration (minutes)"
                  type="number"
                  error={errors.duration?.message}
                  {...register('duration', { valueAsNumber: true })}
                />
              </div>

              <Textarea
                label="Additional Requirements (Optional)"
                placeholder="Any specific requirements, focus areas, or special instructions..."
                rows={4}
                error={errors.requirements?.message}
                {...register('requirements')}
              />

              <Button
                type="submit"
                size="lg"
                isLoading={isGenerating}
                className="w-full"
              >
                {isGenerating ? 'Generating...' : 'Generate Assignment'}
              </Button>
            </form>
          </CardContent>
        </Card>

        {/* Info Section */}
        <div className="space-y-6">
          <Card className="bg-gradient-to-br from-primary-50 to-secondary-50 border-primary-100">
            <CardContent className="p-6">
              <CardTitle className="mb-4 flex items-center gap-2">
                <svg className="w-6 h-6 text-primary-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
                How It Works
              </CardTitle>
              <div className="space-y-3 text-gray-700">
                <p>1. Fill in the assignment details on the left</p>
                <p>2. Our AI will create a complete assignment</p>
                <p>3. Review, copy, and use in your classroom</p>
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardContent className="p-6">
              <CardTitle className="mb-4">What You Get</CardTitle>
              <ul className="space-y-2 text-gray-700">
                <li className="flex items-center gap-2">
                  <svg className="w-5 h-5 text-green-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                  </svg>
                  Clear assignment title
                </li>
                <li className="flex items-center gap-2">
                  <svg className="w-5 h-5 text-green-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                  </svg>
                  Learning objectives
                </li>
                <li className="flex items-center gap-2">
                  <svg className="w-5 h-5 text-green-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                  </svg>
                  Step-by-step instructions
                </li>
                <li className="flex items-center gap-2">
                  <svg className="w-5 h-5 text-green-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                  </svg>
                  Tasks with mark allocation
                </li>
                <li className="flex items-center gap-2">
                  <svg className="w-5 h-5 text-green-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                  </svg>
                  Evaluation criteria
                </li>
              </ul>
            </CardContent>
          </Card>
        </div>
      </div>

      {/* Result Modal */}
      <Modal
        isOpen={showResult}
        onClose={() => setShowResult(false)}
        title="Generated Assignment"
        size="xl"
      >
        <div className="max-h-[70vh] overflow-y-auto pr-2">
          <div className="prose prose-lg max-w-none">
            {formatContent(generatedContent)}
          </div>
        </div>
        <div className="flex justify-end gap-3 mt-6 pt-4 border-t">
          <Button variant="outline" onClick={() => setShowResult(false)}>
            Close
          </Button>
          <Button onClick={handleCopy} variant={copySuccess ? 'secondary' : 'primary'}>
            {copySuccess ? (
              <>
                <svg className="w-5 h-5 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
                Copied!
              </>
            ) : (
              <>
                <svg className="w-5 h-5 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 5H6a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2v-1M8 5a2 2 0 002 2h2a2 2 0 002-2M8 5a2 2 0 012-2h2a2 2 0 012 2m0 0h2a2 2 0 012 2v3m2 4H10m0 0l3-3m-3 3l3 3" />
                </svg>
                Copy to Clipboard
              </>
            )}
          </Button>
        </div>
      </Modal>

      {/* Loading Overlay */}
      {isGenerating && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-2xl p-8 flex flex-col items-center">
            <LoadingSpinner size="lg" />
            <p className="mt-4 text-lg font-medium text-gray-700">Generating assignment...</p>
            <p className="text-gray-500">This may take a few seconds</p>
          </div>
        </div>
      )}
    </PageContainer>
  )
}
