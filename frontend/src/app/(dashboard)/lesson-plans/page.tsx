'use client'

import { useState } from 'react'
import Link from 'next/link'
import Button from '@/components/ui/Button'
import Card, { CardContent, CardDescription, CardTitle } from '@/components/ui/Card'
import PageContainer, { PageHeader } from '@/components/ui/PageContainer'

export default function LessonPlansListPage() {
  const [lessonPlans] = useState<any[]>([]) // Placeholder for now

  return (
    <PageContainer>
      <PageHeader
        title="Lesson Plans"
        description="View and manage your AI-generated lesson plans"
        action={
          <Link href="/lesson-plans/new">
            <Button>
              <svg className="w-5 h-5 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
              </svg>
              Generate New
            </Button>
          </Link>
        }
      />

      {lessonPlans.length === 0 ? (
        <Card className="text-center py-16">
          <CardContent>
            <div className="w-20 h-20 bg-green-100 rounded-2xl flex items-center justify-center mx-auto mb-6">
              <svg className="w-10 h-10 text-green-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
              </svg>
            </div>
            <CardTitle className="text-xl mb-2">No Lesson Plans Yet</CardTitle>
            <CardDescription className="mb-6">
              Generate your first lesson plan using AI
            </CardDescription>
            <Link href="/lesson-plans/new">
              <Button>Generate Lesson Plan</Button>
            </Link>
          </CardContent>
        </Card>
      ) : (
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
          {/* Lesson plans will be listed here */}
        </div>
      )}
    </PageContainer>
  )
}
