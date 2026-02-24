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

const lessonPlanSchema = z.object({
  subject: z.string().min(1, 'Subject is required'),
  grade: z.string().min(1, 'Grade is required'),
  topic: z.string().min(1, 'Topic is required'),
  duration: z.number().min(1, 'Duration must be at least 1 minute'),
  objectives: z.string().optional(),
})

type LessonPlanFormData = z.infer<typeof lessonPlanSchema>

export default function NewLessonPlanPage() {
  const [isGenerating, setIsGenerating] = useState(false)
  const [generatedContent, setGeneratedContent] = useState('')
  const [showResult, setShowResult] = useState(false)
  const [copySuccess, setCopySuccess] = useState(false)

  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm<LessonPlanFormData>({
    resolver: zodResolver(lessonPlanSchema),
    defaultValues: {
      duration: 45,
    },
  })

  const onSubmit = async (data: LessonPlanFormData) => {
    setIsGenerating(true)
    try {
      const response = await aiApi.generateLessonPlan({
        subject: data.subject,
        grade: data.grade,
        topic: data.topic,
        duration: data.duration,
        objectives: data.objectives,
      })
      
      setGeneratedContent(response.data.content)
      setShowResult(true)
    } catch (error: any) {
      alert(error.response?.data?.detail || 'Failed to generate lesson plan. Please try again.')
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
      } else if (line.startsWith('#### ')) {
        return <h4 key={index} className="text-lg font-semibold text-gray-700 mt-4 mb-2">{line.replace('#### ', '')}</h4>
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
        title="Generate Lesson Plan"
        description="Create detailed lesson plans with objectives, activities, and assessments"
      />

      <div className="grid lg:grid-cols-2 gap-8">
        <Card>
          <CardContent className="p-6">
            <CardTitle className="mb-6">Lesson Details</CardTitle>
            <form onSubmit={handleSubmit(onSubmit)} className="space-y-5">
              <Input
                label="Subject"
                placeholder="e.g., Science, History"
                error={errors.subject?.message}
                {...register('subject')}
              />

              <Input
                label="Grade Level"
                placeholder="e.g., Grade 7, Middle School"
                error={errors.grade?.message}
                {...register('grade')}
              />

              <Input
                label="Topic"
                placeholder="e.g., Photosynthesis, World War II"
                error={errors.topic?.message}
                {...register('topic')}
              />

              <Input
                label="Duration (minutes)"
                type="number"
                placeholder="e.g., 45, 60"
                error={errors.duration?.message}
                {...register('duration', { valueAsNumber: true })}
              />

              <Textarea
                label="Learning Objectives (Optional)"
                placeholder="Enter learning objectives separated by commas (e.g., Understand photosynthesis, Identify plant parts)"
                rows={3}
                error={errors.objectives?.message}
                {...register('objectives')}
              />

              <Button
                type="submit"
                size="lg"
                isLoading={isGenerating}
                className="w-full"
              >
                {isGenerating ? 'Generating...' : 'Generate Lesson Plan'}
              </Button>
            </form>
          </CardContent>
        </Card>

        <div className="space-y-6">
          <Card className="bg-gradient-to-br from-green-50 to-primary-50 border-green-100">
            <CardContent className="p-6">
              <CardTitle className="mb-4 flex items-center gap-2">
                <svg className="w-6 h-6 text-green-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
                How It Works
              </CardTitle>
              <div className="space-y-3 text-gray-700">
                <p>1. Enter your lesson topic and details</p>
                <p>2. AI creates a complete lesson plan</p>
                <p>3. Includes all teaching phases</p>
                <p>4. Ready to use in your classroom</p>
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardContent className="p-6">
              <CardTitle className="mb-4">Lesson Plan Includes</CardTitle>
              <ul className="space-y-2 text-gray-700">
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
                  Materials needed
                </li>
                <li className="flex items-center gap-2">
                  <svg className="w-5 h-5 text-green-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                  </svg>
                  Introduction & Hook
                </li>
                <li className="flex items-center gap-2">
                  <svg className="w-5 h-5 text-green-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                  </svg>
                  Teaching activities
                </li>
                <li className="flex items-center gap-2">
                  <svg className="w-5 h-5 text-green-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                  </svg>
                  Assessment methods
                </li>
                <li className="flex items-center gap-2">
                  <svg className="w-5 h-5 text-green-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                  </svg>
                  Differentiation strategies
                </li>
                <li className="flex items-center gap-2">
                  <svg className="w-5 h-5 text-green-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                  </svg>
                  Homework suggestions
                </li>
              </ul>
            </CardContent>
          </Card>
        </div>
      </div>

      <Modal
        isOpen={showResult}
        onClose={() => setShowResult(false)}
        title="Generated Lesson Plan"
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

      {isGenerating && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-2xl p-8 flex flex-col items-center">
            <LoadingSpinner size="lg" />
            <p className="mt-4 text-lg font-medium text-gray-700">Generating lesson plan...</p>
            <p className="text-gray-500">This may take a few seconds</p>
          </div>
        </div>
      )}
    </PageContainer>
  )
}
