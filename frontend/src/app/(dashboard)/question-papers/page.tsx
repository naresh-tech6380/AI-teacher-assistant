'use client'

import { useState, useEffect } from 'react'
import Link from 'next/link'
import { questionPapersApi } from '@/lib/api'
import Button from '@/components/ui/Button'
import Card, { CardContent, CardDescription, CardTitle } from '@/components/ui/Card'
import PageContainer, { PageHeader } from '@/components/ui/PageContainer'
import LoadingSpinner from '@/components/ui/LoadingSpinner'

interface QuestionPaper {
  id: number
  title: string
  subject: string
  exam_type: string
  total_marks: number
  duration_minutes: number
  created_at: string
}

export default function QuestionPapersListPage() {
  const [papers, setPapers] = useState<QuestionPaper[]>([])
  const [isLoading, setIsLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    loadPapers()
  }, [])

  const loadPapers = async () => {
    try {
      const response = await questionPapersApi.getAll()
      setPapers(response.data)
    } catch (err: any) {
      setError('Failed to load question papers')
    } finally {
      setIsLoading(false)
    }
  }

  if (isLoading) {
    return (
      <PageContainer>
        <div className="flex items-center justify-center h-64">
          <LoadingSpinner size="lg" />
        </div>
      </PageContainer>
    )
  }

  return (
    <PageContainer>
      <PageHeader
        title="Question Papers"
        description="View and manage your AI-generated question papers"
        action={
          <Link href="/question-papers/new">
            <Button>
              <svg className="w-5 h-5 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
              </svg>
              Generate New
            </Button>
          </Link>
        }
      />

      {error && (
        <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg mb-6">
          {error}
        </div>
      )}

      {papers.length === 0 ? (
        <Card className="text-center py-16">
          <CardContent>
            <div className="w-20 h-20 bg-secondary-100 rounded-2xl flex items-center justify-center mx-auto mb-6">
              <svg className="w-10 h-10 text-secondary-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
              </svg>
            </div>
            <CardTitle className="text-xl mb-2">No Question Papers Yet</CardTitle>
            <CardDescription className="mb-6">
              Generate your first question paper using AI
            </CardDescription>
            <Link href="/question-papers/new">
              <Button>Generate Question Paper</Button>
            </Link>
          </CardContent>
        </Card>
      ) : (
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
          {papers.map((paper) => (
            <Card key={paper.id} hover>
              <CardContent className="p-6">
                <div className="flex items-start justify-between mb-4">
                  <div className="flex-1">
                    <CardTitle className="text-lg mb-1 line-clamp-2">{paper.title}</CardTitle>
                    <CardDescription>{paper.subject}</CardDescription>
                  </div>
                  <span className="ml-2 px-2 py-1 text-xs font-medium rounded-full bg-secondary-100 text-secondary-800">
                    {paper.exam_type}
                  </span>
                </div>
                
                <div className="grid grid-cols-2 gap-4 mb-4 text-sm text-gray-600">
                  <div className="flex items-center gap-2">
                    <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                    </svg>
                    {paper.total_marks} marks
                  </div>
                  <div className="flex items-center gap-2">
                    <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                    </svg>
                    {paper.duration_minutes} min
                  </div>
                </div>

                <Link href={`/question-papers/${paper.id}`}>
                  <Button variant="outline" size="sm" className="w-full">
                    View Paper
                  </Button>
                </Link>
              </CardContent>
            </Card>
          ))}
        </div>
      )}
    </PageContainer>
  )
}
